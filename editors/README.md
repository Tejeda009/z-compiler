# Editor extensions for the Z language

This directory collects editor integrations for the Z programming language.

Currently included:

- [`vscode/`](vscode/): syntax highlighting, snippets, and commands to compile
  and run Z files in Visual Studio Code.
- [`vim/`](vim/): a syntax file for Vim and Neovim.

## VS Code

The extension in [`vscode/`](vscode/) is self-contained JavaScript and can be
installed without publishing to the marketplace:

```sh
cd editors/vscode
npm install
npx @vscode/vsce package
code --install-extension z-lang-*.vsix
```

For quick testing during development, copy or symlink `editors/vscode` into
`~/.vscode/extensions/z-lang` and reload the window.

Run the extension helper tests with:

```sh
cd editors/vscode
npm test
```

## Vim

Copy or symlink [`vim/syntax/z.vim`](vim/syntax/z.vim) into
`~/.vim/syntax/` (or `~/.config/nvim/syntax/` for Neovim) and add a filetype
detection line to your `.vimrc` or `init.vim`:

```vim
autocmd BufRead,BufNewFile *.z set filetype=z
```

Both integrations derive their keyword and type lists directly from
`src/Lexer/Lexer.java` in this repository, so they highlight exactly the
tokens the compiler accepts.
