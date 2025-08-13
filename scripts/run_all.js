// run_all.js
const { execSync } = require("child_process");
const config = require("./portable.config.js");

Object.values(config.scripts).forEach(scriptPath => {
  if (scriptPath.endsWith(".py")) {
    execSync(`"${config.bin.python}" "${scriptPath}"`, { stdio: "inherit" });
  } else if (scriptPath.endsWith(".js")) {
    execSync(`"${config.bin.node}" "${scriptPath}"`, { stdio: "inherit" });
  }
});
