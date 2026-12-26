import { defineConfig } from "blume";

import { v1Redirects } from "./v1-redirects";

export default defineConfig({
  versions: {
    current: { label: "v2", badge: "Latest" },
    archived: [{ id: "v1", label: "v1" }],
  },
  title: "RDEToolKit Documentation",
  logo: {
    image: {
      light: "/logo/rdetoolkit-dark.svg",
      dark: "/logo/rdetoolkit-lite.svg",
      alt: "RDEToolKit",
    },
    text: "RDEToolKit",
  },
  content: {
    root: ".",
    include: ["**/*.{md,mdx}"],
    exclude: [
      "node_modules/**",
      "dist/**",
      "public/**",
      "overrides/**",
      "usage/**",
      "development/**",
      "ga_debuggability_contract.md",
      "v2_architecture.md",
    ],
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
  redirects: v1Redirects,
});
