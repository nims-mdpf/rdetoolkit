import { defineConfig } from "blume";
import { script } from "blume/analytics";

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
  analytics: [
    script({ src: "/dify/chatbot-config.js" }),
    script({ src: "/dify/chatbot-size.js" }),
    script({
      src: "https://dify.escidoc.jp/embed.min.js",
      strategy: "defer",
      attributes: { id: "miUabi3XxqUrpE7E" },
    }),
  ],
});
