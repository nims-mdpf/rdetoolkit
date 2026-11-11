(function() {
  'use strict';

  // 展開ボタンのみを削除する関数（閉じるボタンは維持）
  function removeExpandButtonsOnly() {
    const chatWindow = document.getElementById('dify-chatbot-bubble-window');
    if (!chatWindow) return;

    // すべてのボタンをチェック
    const buttons = chatWindow.querySelectorAll('button, [role="button"]');
    buttons.forEach(button => {
      // ボタンの情報を取得
      const ariaLabel = (button.getAttribute('aria-label') || '').toLowerCase();
      const title = (button.getAttribute('title') || '').toLowerCase();
      const className = (button.className || '').toLowerCase();
      const innerHTML = button.innerHTML.toLowerCase();
      const textContent = (button.textContent || '').toLowerCase();

      // 展開関連のキーワード
      const expandKeywords = ['expand', 'fullscreen', 'maximize', 'enlarge', 'full-screen'];
      // 閉じる関連のキーワード（これらは維持）
      const closeKeywords = ['close', 'minimize', 'hide', '×', 'x', '关闭', '閉じる'];

      // 展開ボタンかどうか判定
      const isExpandButton = expandKeywords.some(keyword =>
        ariaLabel.includes(keyword) ||
        title.includes(keyword) ||
        className.includes(keyword) ||
        innerHTML.includes(keyword) ||
        textContent.includes(keyword)
      );

      // 閉じるボタンかどうか判定
      const isCloseButton = closeKeywords.some(keyword =>
        ariaLabel.includes(keyword) ||
        title.includes(keyword) ||
        className.includes(keyword) ||
        innerHTML.includes(keyword) ||
        textContent.includes(keyword)
      );

      // 展開ボタンで、かつ閉じるボタンでない場合のみ削除
      if (isExpandButton && !isCloseButton) {
        button.style.display = 'none';
        button.style.visibility = 'hidden';
        button.style.pointerEvents = 'none';
        button.disabled = true;
        // 完全に削除を試みる
        try {
          button.remove();
        } catch(e) {
          // removeが失敗した場合は非表示のまま
        }
      }
    });

    // SVGアイコンによる判定（展開アイコンのみ削除）
    const svgs = chatWindow.querySelectorAll('svg');
    svgs.forEach(svg => {
      const parentButton = svg.closest('button, [role="button"]');
      if (!parentButton) return;

      // 親ボタンが既に処理されている場合はスキップ
      if (parentButton.style.display === 'none') return;

      // SVGのパスを確認（一般的な展開アイコンのパターン）
      const svgHTML = svg.innerHTML.toLowerCase();
      const viewBox = svg.getAttribute('viewBox');

      // 展開アイコンの特徴（四隅への矢印など）
      const isExpandIcon = (
        svgHTML.includes('m7 14h-2v5h5v-2h-3v-3') || // 一般的な展開アイコン
        svgHTML.includes('m14 10v-3h3v3h2v-5h-5') || // 一般的な展開アイコン
        (viewBox === '0 0 24 24' && svgHTML.includes('path') && svgHTML.includes('m'))
      );

      // 閉じるアイコンの特徴（×マークなど）
      const isCloseIcon = (
        svgHTML.includes('m18 6l-12 12') || // ×アイコン
        svgHTML.includes('m6 18l12-12') || // ×アイコン
        svgHTML.includes('close') ||
        svgHTML.includes('×')
      );

      // 展開アイコンで、かつ閉じるアイコンでない場合のみ削除
      if (isExpandIcon && !isCloseIcon) {
        parentButton.style.display = 'none';
        parentButton.disabled = true;
        try {
          parentButton.remove();
        } catch(e) {}
      }
    });
  }

  // サイズを固定する関数（表示状態は変更しない）
  function enforceFixedSize() {
    const chatWindow = document.getElementById('dify-chatbot-bubble-window');
    if (!chatWindow) return;

    // 現在の表示状態を保持
    const currentDisplay = window.getComputedStyle(chatWindow).display;
    const isVisible = currentDisplay !== 'none';

    // サイズのみを固定（displayは変更しない）
    if (isVisible) {
      // サイズ関連のスタイルのみ設定
      Object.assign(chatWindow.style, {
        width: '384px',
        height: '640px',
        minWidth: '384px',
        minHeight: '640px',
        maxWidth: '384px',
        maxHeight: '640px',
        position: 'fixed',
        bottom: '90px',
        right: '20px',
        left: 'auto',
        top: 'auto',
        resize: 'none'
      });
    }

    // フルスクリーン関連の属性を削除
    chatWindow.removeAttribute('data-fullscreen');
    chatWindow.removeAttribute('data-expanded');
    chatWindow.classList.remove('fullscreen', 'expanded', 'maximized');
  }

  // 初期化関数
  function initialize() {
    removeExpandButtonsOnly();
    enforceFixedSize();
  }

  // 複数のタイミングで実行
  document.addEventListener('DOMContentLoaded', initialize);
  window.addEventListener('load', initialize);

  // 遅延実行
  setTimeout(initialize, 100);
  setTimeout(initialize, 500);
  setTimeout(initialize, 1000);
  setTimeout(initialize, 2000);

  // 定期的にチェック（展開ボタンの削除のみ）
  setInterval(removeExpandButtonsOnly, 2000);

  // DOM変更を監視（展開ボタンが追加されたら削除）
  const observer = new MutationObserver(function(mutations) {
    // 新しい要素が追加された場合のみチェック
    const hasNewNodes = mutations.some(mutation => mutation.addedNodes.length > 0);
    if (hasNewNodes) {
      setTimeout(removeExpandButtonsOnly, 50);
    }
  });

  if (document.body) {
    observer.observe(document.body, {
      childList: true,
      subtree: true
    });
  }

  // ResizeObserverでサイズ変更を監視
  if (typeof ResizeObserver !== 'undefined') {
    const resizeObserver = new ResizeObserver(entries => {
      for (let entry of entries) {
        if (entry.target.id === 'dify-chatbot-bubble-window') {
          // サイズが変更されたら固定サイズに戻す
          const chatWindow = entry.target;
          const currentDisplay = window.getComputedStyle(chatWindow).display;
          if (currentDisplay !== 'none') {
            enforceFixedSize();
          }
        }
      }
    });

    setTimeout(() => {
      const chatWindow = document.getElementById('dify-chatbot-bubble-window');
      if (chatWindow) {
        resizeObserver.observe(chatWindow);
      }
    }, 1000);
  }

  // フルスクリーンイベントを阻止
  document.addEventListener('fullscreenchange', function(e) {
    if (document.fullscreenElement) {
      const chatWindow = document.getElementById('dify-chatbot-bubble-window');
      if (chatWindow && chatWindow.contains(document.fullscreenElement)) {
        if (document.exitFullscreen) {
          document.exitFullscreen();
        }
      }
    }
    enforceFixedSize();
  });
})();
