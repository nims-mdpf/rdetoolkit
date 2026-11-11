import { defineConfig } from "blume";

export default defineConfig({
  versions: {
    current: { label: "v2", badge: "Latest" },
    archived: [{ id: "v1", label: "v1" }],
  },
  title: "RDEToolKit Documentation",
  logo: "/logo.png",
  content: {
    root: ".",
    include: ["**/*.{md,mdx}"],
    exclude: ["node_modules/**", "dist/**", "public/**", "overrides/**"],
  },
  deployment: {
    site: "https://nims-mdpf.github.io",
    base: "/rdetoolkit",
  },
  i18n: {
    defaultLocale: "ja",
    locales: [
      { code: "ja", label: "日本語" },
      { code: "en", label: "English" },
    ],
  },
  github: {
    owner: "nims-mdpf",
    repo: "rdetoolkit",
    dir: "docs",
  },
  theme: {
    accent: { light: "#4051b5", dark: "#5488e8" },
    fonts: { body: { name: "Noto Sans JP" } },
  },
  navigation: {
    sidebar: { display: "group" },
  },
  redirects: [
    { from: "/README_ja", to: "/" },
    { from: "/usage/config/config", to: "/user-guide/config" },
    { from: "/usage/structured_process/structured", to: "/user-guide/structured-processing" },
    { from: "/usage/structured_process/development_guide", to: "/user-guide/structured-processing" },
  ],
});
