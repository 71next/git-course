(() => {
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { /* 無痕或封鎖儲存時略過 */ } },
  };

  // 深色／淺色切換：預設跟系統，按過就記住
  const root = document.documentElement;
  const sysDark = matchMedia("(prefers-color-scheme: dark)");
  const isDark = () => (root.dataset.theme || (sysDark.matches ? "dark" : "light")) === "dark";
  const themeBtn = document.querySelector(".theme");
  const paint = () => { themeBtn.textContent = isDark() ? "☀ 淺色" : "☾ 深色"; };
  themeBtn.addEventListener("click", () => {
    root.dataset.theme = isDark() ? "light" : "dark";
    store.set("git-handout:theme", root.dataset.theme);
    paint();
  });
  sysDark.addEventListener("change", paint);
  paint();

  // 程式碼區塊加「複製」按鈕
  document.querySelectorAll("main pre").forEach((pre) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy";
    btn.textContent = "複製";
    btn.addEventListener("click", async () => {
      const text = pre.querySelector("code")?.innerText ?? pre.innerText;
      try {
        await navigator.clipboard.writeText(text.replace(/\n$/, ""));
        btn.textContent = "已複製";
      } catch {
        btn.textContent = "請手動選取";
      }
      setTimeout(() => (btn.textContent = "複製"), 1500);
    });
    pre.appendChild(btn);
  });

  // 截圖點了放大，再點一下或按 Esc 關閉
  const closeBox = () => document.querySelector(".lightbox")?.remove();
  document.querySelectorAll("main .shot img").forEach((img) => {
    img.addEventListener("click", () => {
      const box = document.createElement("div");
      box.className = "lightbox";
      box.setAttribute("role", "dialog");
      box.setAttribute("aria-label", img.alt);
      const big = img.cloneNode();
      big.loading = "eager";
      box.appendChild(big);
      box.addEventListener("click", closeBox);
      document.body.appendChild(box);
    });
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeBox(); });

  // 自我檢核勾選狀態記在這台瀏覽器
  document.querySelectorAll("main input.cb").forEach((cb, i) => {
    const key = `git-handout:cb:${i}`;
    if (store.get(key) === "1") cb.checked = true;
    cb.addEventListener("change", () => store.set(key, cb.checked ? "1" : "0"));
  });

  // 目錄：寬螢幕固定展開，手機點了連結就收起
  const toc = document.querySelector(".sidebar .toc");
  const wide = matchMedia("(min-width: 1100px)");
  const syncToc = () => { if (wide.matches) toc.open = true; };
  syncToc();
  wide.addEventListener("change", syncToc);
  toc.addEventListener("click", (e) => {
    if (e.target.closest("a") && !wide.matches) toc.open = false;
  });

  // 目錄標示目前閱讀的段落
  const links = new Map([...toc.querySelectorAll("a")].map((a) => [a.hash.slice(1), a]));
  const heads = [...document.querySelectorAll("main h1[id], main h2[id]")];
  let current;
  const mark = () => {
    let id = heads[0]?.id;
    for (const h of heads) {
      if (h.getBoundingClientRect().top < 120) id = h.id; else break;
    }
    if (id === current) return;
    links.get(current)?.classList.remove("active");
    const a = links.get(id);
    a?.classList.add("active");
    if (a && wide.matches) a.scrollIntoView({ block: "nearest" });
    current = id;
  };
  addEventListener("scroll", mark, { passive: true });
  mark();
})();
