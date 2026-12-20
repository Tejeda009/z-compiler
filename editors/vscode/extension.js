"use strict";

const vscode = require("vscode");
const cp = require("child_process");
const fs = require("fs");
const path = require("path");
const { compilerArgs, defaultOutputPath, pickCompilerJar } = require("./lib/compile");

function findCompilerJar(workspaceRoot) {
  if (!workspaceRoot) {
    return null;
  }
  const targetDir = path.join(workspaceRoot, "target");
  let names;
  try {
    names = fs.readdirSync(targetDir);
  } catch (err) {
    return null;
  }
  const jar = pickCompilerJar(names);
  return jar ? path.join(targetDir, jar) : null;
}

function compile(sourcePath, workspaceRoot, thenRun) {
  const jar = findCompilerJar(workspaceRoot);
  if (!jar) {
    vscode.window.showErrorMessage(
      "Z: no compiler jar found. Build it first with: mvn --batch-mode --no-transfer-progress clean package"
    );
    return;
  }

  const outPath = defaultOutputPath(sourcePath);
  const args = compilerArgs(jar, sourcePath, outPath);

  const terminal = vscode.window.createTerminal("Z compiler");
  const parts = ["java"].concat(args.map((a) => `'${a.replace(/'/g, "'\\''")}'`));
  terminal.sendText(parts.join(" "));
  terminal.show();

  if (thenRun) {
    cp.execFile("java", args, { cwd: path.dirname(sourcePath) }, (err) => {
      if (err) {
        vscode.window.showErrorMessage("Z: compilation failed: " + err.message);
        return;
      }
      terminal.sendText(`'${outPath.replace(/'/g, "'\\''")}'`);
    });
  }
}

function withActiveZFile(callback) {
  const editor = vscode.window.activeTextEditor;
  if (!editor) {
    vscode.window.showErrorMessage("Z: open a .z file first");
    return;
  }
  const doc = editor.document;
  if (doc.languageId !== "z" || !doc.fileName.endsWith(".z")) {
    vscode.window.showErrorMessage("Z: the active file is not a .z file");
    return;
  }
  if (doc.isDirty) {
    doc.save().then((saved) => {
      if (saved) {
        callback(doc.fileName);
      }
    });
    return;
  }
  callback(doc.fileName);
}

function workspaceRootFor(fileName) {
  const folder = vscode.workspace.getWorkspaceFolder(vscode.Uri.file(fileName));
  return folder ? folder.uri.fsPath : null;
}

function activate(context) {
  context.subscriptions.push(
    vscode.commands.registerCommand("z.compileFile", () => {
      withActiveZFile((fileName) => {
        compile(fileName, workspaceRootFor(fileName), false);
      });
    })
  );

  context.subscriptions.push(
    vscode.commands.registerCommand("z.compileAndRun", () => {
      withActiveZFile((fileName) => {
        compile(fileName, workspaceRootFor(fileName), true);
      });
    })
  );
}

function deactivate() {}

module.exports = {
  activate,
  deactivate,
};
