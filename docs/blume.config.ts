import { defineConfig } from "blume";

export default defineConfig({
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
});
