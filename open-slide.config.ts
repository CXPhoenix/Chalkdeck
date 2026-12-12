import type { OpenSlideConfig } from '@open-slide/core';

const openSlideConfig: OpenSlideConfig = {
  // 本機 dev/build 維持 root '/'；CI 部署走 custom domain（chalkdeck.rtfm.diy，服務於根目錄），
  // workflow 設 OSD_BASE=/。若日後改回 github.io 子路徑（/<repo>/）服務，需改回 /<repo>/，否則 assets 全 404。
  // 注意：設了 OPEN_SLIDE_MANAGED_CORE=1 時 open-slide 一律用 '/'、不讀這裡的 base。
  // `pnpm dev` 有設；`pnpm build`、`pnpm preview` 沒設，所以會讀。不要把這個變數 export 到 shell。
  base: process.env.OSD_BASE || '/',
  // agent panel 停用：它讓本機 Claude Code／Codex 從 dev UI 直接改 repo 裡任何檔案，
  // 不經兩條軌道要求的審查；官方設定也無法把權限模式鎖在 Supervised。見 AGENTS.md「Updating open-slide」。
  agent: { enabled: false },
};

export default openSlideConfig;
