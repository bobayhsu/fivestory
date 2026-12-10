/* 全站上課通行碼鎖：只要修改下方 CLASS_PASSCODE 並推送上線，全站即刻換新密碼 */
(function () {
  'use strict';
  // 暫停通行碼；要恢復時改為 true。
  var CLASS_GATE_ENABLED = false;
  if (!CLASS_GATE_ENABLED) return;
  // ==========================================
  // 修改這裡的密碼，全站就會一起換成新通行碼：
  var CLASS_PASSCODE = '3904';
  // ==========================================

  var STORAGE_KEY = 'fivestory_class_gate_' + CLASS_PASSCODE;
  try {
    if (sessionStorage.getItem(STORAGE_KEY) === '1') return;
  } catch (_) {}

  var hideStyle = document.createElement('style');
  hideStyle.id = 'class-gate-hide';
  hideStyle.textContent =
    'html.cg-locked body > *:not(#class-gate-overlay){visibility:hidden!important;pointer-events:none!important}' +
    'html.cg-locked{overflow:hidden!important}';
  document.documentElement.classList.add('cg-locked');
  (document.head || document.documentElement).appendChild(hideStyle);

  function mount() {
    if (document.getElementById('class-gate-overlay')) return;
    var overlay = document.createElement('div');
    overlay.id = 'class-gate-overlay';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', '請輸入上課通行碼');
    overlay.style.cssText =
      'position:fixed;inset:0;z-index:2147483647;background:#ffffff;display:flex;align-items:center;justify-content:center;padding:24px;font-family:"Noto Sans TC","Microsoft JhengHei","PingFang TC",sans-serif;color:#1E1C1A;';

    var card = document.createElement('form');
    card.style.cssText =
      'width:min(420px,100%);background:#ffffff;border:2px solid #E8E2D9;border-radius:20px;padding:36px 28px;box-shadow:0 16px 48px rgba(30,28,26,0.08);text-align:center;';

    var badge = document.createElement('div');
    badge.textContent = '故事課';
    badge.style.cssText =
      'display:inline-block;background:#F5C518;color:#1E1C1A;font-weight:900;font-size:15px;letter-spacing:2px;padding:4px 14px;border-radius:999px;margin-bottom:14px;';

    var title = document.createElement('h1');
    title.textContent = '請輸入上課通行碼';
    title.style.cssText = 'margin:0 0 8px;font-size:26px;font-weight:900;color:#1E1C1A;';

    var desc = document.createElement('p');
    desc.textContent = '本教材僅供當次課程學員使用';
    desc.style.cssText = 'margin:0 0 22px;font-size:15px;color:#6E675F;';

    var input = document.createElement('input');
    input.type = 'password';
    input.inputMode = 'numeric';
    input.autocomplete = 'off';
    input.placeholder = '請輸入通行碼';
    input.setAttribute('aria-label', '上課通行碼');
    input.style.cssText =
      'width:100%;box-sizing:border-box;padding:14px 16px;font-size:22px;text-align:center;letter-spacing:6px;border:2px solid #D8D1C7;border-radius:12px;outline:none;background:#FAF8F5;color:#1E1C1A;font-weight:800;';

    var err = document.createElement('div');
    err.setAttribute('role', 'alert');
    err.style.cssText = 'min-height:22px;margin:10px 0 14px;font-size:14px;font-weight:700;color:#C41F27;';

    var btn = document.createElement('button');
    btn.type = 'submit';
    btn.textContent = '進入課程';
    btn.style.cssText =
      'width:100%;padding:14px 20px;border:0;border-radius:12px;background:#1E1C1A;color:#ffffff;font-size:17px;font-weight:800;cursor:pointer;';

    card.append(badge, title, desc, input, err, btn);
    overlay.appendChild(card);
    document.body.appendChild(overlay);

    // 防止底層投影片快捷鍵在輸入密碼時被觸發
    ['keydown', 'keyup', 'keypress', 'click'].forEach(function (ev) {
      overlay.addEventListener(ev, function (e) {
        e.stopPropagation();
      });
    });

    card.addEventListener('submit', function (e) {
      e.preventDefault();
      if (input.value.trim() === CLASS_PASSCODE) {
        try {
          sessionStorage.setItem(STORAGE_KEY, '1');
        } catch (_) {}
        document.documentElement.classList.remove('cg-locked');
        if (hideStyle.parentNode) hideStyle.parentNode.removeChild(hideStyle);
        if (overlay.parentNode) overlay.parentNode.removeChild(overlay);
      } else {
        err.textContent = '通行碼錯誤，請重新輸入';
        input.value = '';
        input.focus();
      }
    });

    setTimeout(function () {
      try { input.focus(); } catch (_) {}
    }, 50);
  }

  if (document.body) mount();
  else document.addEventListener('DOMContentLoaded', mount);
})();
