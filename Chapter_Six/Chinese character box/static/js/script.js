/* ============================================================
   汉字谜盒控制台 — 交互逻辑
   仅负责前端交互与接口对接，大模型逻辑由后端实现。
   ============================================================ */

/**
 * ────────────────────────────────────────────────────────────
 * 【接口配置区】只需修改这里即可对接你的后端
 * ────────────────────────────────────────────────────────────
 *
 * 需要对接的字段清单（在 FIELD 中集中定义）：
 *
 *  1) 新建游戏接口  POST  {BASE_URL}{CREATE_GAME}
 *     请求体  ：默认 {} （如后端需要参数，在 apiCreateGame() 中补充）
 *     响应字段：FIELD.GAME_ID    → 游戏唯一 ID（字符串/数字）
 *               FIELD.GAME_TITLE  → 会话名称（可选，缺省时用默认名）
 *
 *  2) 发送消息接口  POST  {BASE_URL}{SEND_MESSAGE}（{gameId} 会被替换）
 *     请求体  ：{ [FIELD.MESSAGE_CONTENT]: 用户输入的文字 }
 *     响应字段：FIELD.REPLY_CONTENT  → AI 的回复文字
 *
 *  若后端把业务数据包裹在 data 中（如 { code: 0, data: {...} }），
 *  将 RESPONSE_DATA_PATH 设为 'data' 即可。
 *
 *  本地无后端时，把 MOCK_MODE 设为 true 可体验完整交互（默认已开启）；
 *  对接真实后端时改为 false。
 */
const API = {
  MOCK_MODE: false,                       // ← 对接真实后端时改为 false
  BASE_URL: 'http://localhost:8000',                          // ← 例：'http://localhost:8000'
  RESPONSE_DATA_PATH: '',                // ← 例：'data'（无包裹则留空）

  CREATE_GAME: '/api/games',             // ← 新建游戏接口路径
  SEND_MESSAGE: '/api/games/{gameId}/messages', // ← 发送消息接口路径（{gameId} 为占位符）

  FIELD: {
    GAME_ID:         'id',      // ← 响应中「游戏 ID」的字段
    GAME_TITLE:      'title',   // ← 响应中「会话名称」的字段
    MESSAGE_CONTENT: 'message', // ← 请求体中「用户消息」的字段
    REPLY_CONTENT:   'reply',   // ← 响应中「AI 回复」的字段
  },
};

/* ────────────────────────────────────────────────────────────
   DOM 引用
   ──────────────────────────────────────────────────────────── */
const el = {
  newGameBtn:  document.getElementById('newGameBtn'),
  records:     document.getElementById('gameRecords'),
  chatTitle:   document.querySelector('.chat-title'),
  chatSubtitle:document.getElementById('chatSubtitle'),
  messageList: document.getElementById('messageList'),
  input:       document.getElementById('messageInput'),
  sendBtn:     document.getElementById('sendBtn'),
  toast:       document.getElementById('toast'),
};

/* ────────────────────────────────────────────────────────────
   应用状态
   ──────────────────────────────────────────────────────────── */
const state = {
  games: [],          // [{ id, title, messages: [{ role, content, time, isError }] }]
  currentId: null,    // 当前激活的游戏 ID
  creating: false,
  sending: false,
  mockCounter: 0,
};

/* ────────────────────────────────────────────────────────────
   工具函数
   ──────────────────────────────────────────────────────────── */

/** 取当前时间 HH:MM */
function now() {
  return new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' });
}

/** 解包响应数据（支持 RESPONSE_DATA_PATH） */
function unwrap(json) {
  if (!API.RESPONSE_DATA_PATH) return json;
  return API.RESPONSE_DATA_PATH.split('.').reduce((acc, key) => (acc || {})[key], json) || {};
}

/** 统一请求封装 */
async function request(method, path, body) {
  const url = API.BASE_URL.replace(/\/$/, '') + path;
  const res = await fetch(url, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`请求失败（HTTP ${res.status}）`);
  return unwrap(await res.json());
}

/** 轻量 Toast 提示 */
let toastTimer;
function toast(message, isError = false) {
  clearTimeout(toastTimer);
  el.toast.textContent = message;
  el.toast.classList.toggle('toast--error', isError);
  el.toast.classList.add('is-visible');
  toastTimer = setTimeout(() => el.toast.classList.remove('is-visible'), 2600);
}

/** 构造消息对象 */
function makeMessage(role, content, isError = false) {
  return { role, content, time: now(), isError };
}

/** 取当前游戏 */
function currentGame() {
  return state.games.find(g => g.id === state.currentId) || null;
}

/* ────────────────────────────────────────────────────────────
   渲染
   ──────────────────────────────────────────────────────────── */

/** 渲染左侧游戏记录列表 */
function renderRecords() {
  el.records.textContent = '';

  if (state.games.length === 0) {
    const li = document.createElement('li');
    li.className = 'records-empty';
    li.textContent = '暂无记录';
    el.records.appendChild(li);
    return;
  }

  // 最新创建的排在最前
  [...state.games].reverse().forEach(game => {
    const li = document.createElement('li');
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'record-item' + (game.id === state.currentId ? ' is-active' : '');
    btn.setAttribute('aria-current', game.id === state.currentId ? 'true' : 'false');
    btn.addEventListener('click', () => switchGame(game.id));

    const icon = document.createElement('span');
    icon.className = 'record-icon';
    icon.setAttribute('aria-hidden', 'true');
    icon.textContent = '🎲';

    const main = document.createElement('span');
    main.className = 'record-main';
    const title = document.createElement('span');
    title.className = 'record-title';
    title.textContent = game.title;
    const meta = document.createElement('span');
    meta.className = 'record-meta';
    const last = game.messages[game.messages.length - 1];
    meta.textContent = last ? `${last.time} · ${last.content.slice(0, 12)}` : '暂无消息';
    main.append(title, meta);

    btn.append(icon, main);
    li.appendChild(btn);
    el.records.appendChild(li);
  });
}

/** 渲染中间对话区 */
function renderMessages() {
  el.messageList.textContent = '';
  const game = currentGame();

  if (!game || game.messages.length === 0) {
    const empty = document.createElement('div');
    empty.className = 'empty-state';
    const icon = document.createElement('div');
    icon.className = 'empty-icon';
    icon.setAttribute('aria-hidden', 'true');
    icon.textContent = '🎲';
    const p = document.createElement('p');
    p.textContent = game
      ? '开始输入你的答案，AI 会为你出题~'
      : '点击左侧「新建游戏」开始一场字谜挑战';
    empty.append(icon, p);
    el.messageList.appendChild(empty);
    return;
  }

  game.messages.forEach(msg => {
    const row = document.createElement('div');
    row.className = 'message-row message-row--' + (msg.isError ? 'error' : msg.role);

    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    bubble.textContent = msg.content;

    const time = document.createElement('span');
    time.className = 'message-time';
    time.textContent = msg.time;
    bubble.appendChild(time);

    if (msg.isError) {
      const retry = document.createElement('button');
      retry.type = 'button';
      retry.className = 'btn-retry';
      retry.textContent = '重试';
      retry.addEventListener('click', () => retryLastMessage());
      bubble.appendChild(retry);
    }

    row.appendChild(bubble);
    el.messageList.appendChild(row);
  });
}

/** 显示“正在输入”指示器 */
function showTyping() {
  const row = document.createElement('div');
  row.className = 'message-row message-row--ai';
  row.id = 'typingRow';
  const bubble = document.createElement('div');
  bubble.className = 'message-bubble';
  const dots = document.createElement('span');
  dots.className = 'typing-dots';
  dots.setAttribute('aria-label', 'AI 正在思考');
  dots.innerHTML = '<i></i><i></i><i></i>';
  bubble.appendChild(dots);
  row.appendChild(bubble);
  el.messageList.appendChild(row);
  scrollToBottom();
}

function hideTyping() {
  const row = document.getElementById('typingRow');
  if (row) row.remove();
}

/** 滚动到底部 */
function scrollToBottom() {
  requestAnimationFrame(() => {
    el.messageList.scrollTop = el.messageList.scrollHeight;
  });
}

/** 同步整个视图 */
function render() {
  const game = currentGame();
  el.chatSubtitle.textContent = game ? game.title : '会话名称';
  renderRecords();
  renderMessages();
  syncControls();
  scrollToBottom();
}

/** 同步按钮禁用状态 */
function syncControls() {
  const hasGame = !!currentGame();
  el.input.disabled = !hasGame || state.sending;
  el.sendBtn.disabled = !hasGame || state.sending || !el.input.value.trim();
  el.newGameBtn.disabled = state.creating;
}

/* ────────────────────────────────────────────────────────────
   接口调用（模拟 / 真实）
   ──────────────────────────────────────────────────────────── */

/** 新建游戏 → 返回 { id, title } */
async function apiCreateGame() {
  if (API.MOCK_MODE) {
    await delay(420);
    state.mockCounter += 1;
    return {
      [API.FIELD.GAME_ID]:   `game_${Date.now()}_${state.mockCounter}`,
      [API.FIELD.GAME_TITLE]: `字谜挑战 #${state.mockCounter}`,
    };
  }
  // 【对接点】新建游戏：请求体默认为空对象，如后端需要房间名等参数请在此补充
  return request('POST', API.CREATE_GAME, {});
}

/** 发送消息 → 返回 { reply } */
async function apiSendMessage(gameId, content) {
  if (API.MOCK_MODE) {
    await delay(700 + Math.random() * 500);
    const replies = [
      '谜面：一口咬掉牛尾巴。（打一字）\n提示：想想「牛」字的尾巴被咬掉后会变成什么？',
      '很接近了！再仔细观察谜面的结构，把两个部分组合起来看看。',
      '答对啦！答案是「告」。要不要再来一题？',
      '这个方向不太对哦。给你一个小提示：答案和「口」有关，试着重新组合一下字形。',
      '好问题！这是一道经典字谜，我们先从字形结构入手分析一下吧。',
    ];
    return {
      [API.FIELD.REPLY_CONTENT]: replies[Math.floor(Math.random() * replies.length)],
    };
  }
  // 【对接点】发送消息：字段名由 API.FIELD.MESSAGE_CONTENT 定义
  const body = { [API.FIELD.MESSAGE_CONTENT]: content };
  const path = API.SEND_MESSAGE.replace('{gameId}', encodeURIComponent(gameId));
  return request('POST', path, body);
}

const delay = ms => new Promise(resolve => setTimeout(resolve, ms));

/* ────────────────────────────────────────────────────────────
   交互动作
   ──────────────────────────────────────────────────────────── */

/** 新建游戏：成功后开启新对话，旧对话自动留在“游戏记录”中 */
async function createGame() {
  if (state.creating) return;
  state.creating = true;
  syncControls();

  try {
    const data = await apiCreateGame();
    const id = data[API.FIELD.GAME_ID];
    const title = data[API.FIELD.GAME_TITLE] || `字谜挑战 #${state.games.length + 1}`;
    if (id == null) throw new Error('响应缺少游戏 ID 字段');

    // 旧对话无需删除：state.games 中已保留，切换到新游戏即完成归档
    state.games.push({ id, title, messages: [] });
    state.currentId = id;
    render();
    el.input.focus();
    toast('新游戏已创建，开始挑战吧！');
  } catch (err) {
    toast('新建游戏失败：' + err.message, true);
  } finally {
    state.creating = false;
    syncControls();
  }
}

/** 切换游戏记录 */
function switchGame(id) {
  if (state.sending || id === state.currentId) return;
  state.currentId = id;
  render();
}

/** 发送消息 */
async function sendMessage() {
  const game = currentGame();
  const text = el.input.value.trim();
  if (!game || !text || state.sending) return;

  state.sending = true;
  game.messages.push(makeMessage('user', text));
  el.input.value = '';
  render();
  showTyping();

  try {
    const data = await apiSendMessage(game.id, text);
    const reply = data[API.FIELD.REPLY_CONTENT];
    if (reply == null) throw new Error('响应缺少回复字段');
    game.messages.push(makeMessage('ai', String(reply)));
  } catch (err) {
    game.messages.push(makeMessage('ai', '发送失败：' + err.message, true));
    toast('消息发送失败', true);
  } finally {
    hideTyping();
    state.sending = false;
    render();
    el.input.focus();
  }
}

/** 重试上一条失败的消息（移除错误气泡并以相同内容重发） */
function retryLastMessage() {
  const game = currentGame();
  if (!game || state.sending) return;
  const last = game.messages[game.messages.length - 1];
  if (last && last.isError) {
    game.messages.pop();                       // 移除错误提示
    const prev = game.messages[game.messages.length - 1];
    if (prev && prev.role === 'user') game.messages.pop(); // 移除原用户消息
    el.input.value = prev ? prev.content : '';
    render();
    sendMessage();
  }
}

/* ────────────────────────────────────────────────────────────
   事件绑定 & 初始化
   ──────────────────────────────────────────────────────────── */
el.newGameBtn.addEventListener('click', createGame);
el.sendBtn.addEventListener('click', sendMessage);
el.input.addEventListener('keydown', e => {
  if (e.key === 'Enter') { e.preventDefault(); sendMessage(); }
});
el.input.addEventListener('input', syncControls);

render();
