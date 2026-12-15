return {
  -- Transparent background inheriting foot frosted blur
  {
    "xiyaowong/transparent.nvim",
    lazy = false,
    opts = {
      extra_groups = { "NormalFloat", "NvimTreeNormal", "NeoTreeNormal", "TelescopeNormal" },
    },
  },
  -- Minimalist pill statusline
  {
    "nvim-lualine/lualine.nvim",
    opts = {
      options = {
        theme = "auto",
        component_separators = { left = "·", right = "·" },
        section_separators = { left = "", right = "" },
      },
    },
  },
}
