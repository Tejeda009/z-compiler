" Vim syntax file for the Z programming language
" Language: Z
" Maintainer: the-big-zed contributors
" Latest revision: derived from src/Lexer/Lexer.java

if exists("b:current_syntax")
  finish
endif

syn keyword zKeyword proc ret if else eif for break continue import extern cn mut struct alloc free
syn keyword zBoolean true false
syn keyword zType int32 int64 uint32 uint64 flt32 flt64 bool str void ptr

syn match zOperator "->"
syn match zOperator "=="
syn match zOperator "!="
syn match zOperator "<="
syn match zOperator ">="
syn match zOperator "\.\.\."
syn match zOperator "[-+*/%<>=&|]"

syn match zNumber "\<[0-9]\+\(\.[0-9]\+\)\?\([eE][0-9]\+\)\?\>"

syn region zString start=+"+ skip=+\\"+ end=+"+
syn match zEscape /\\[ntr\\"0]/ contained

syn match zComment "//.*$"
syn region zComment start="/\*" end="\*/"

hi def link zKeyword Keyword
hi def link zBoolean Boolean
hi def link zType Type
hi def link zOperator Operator
hi def link zNumber Number
hi def link zString String
hi def link zEscape SpecialChar
hi def link zComment Comment

let b:current_syntax = "z"
