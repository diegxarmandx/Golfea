const { getDefaultConfig } = require("expo/metro-config");

const config = getDefaultConfig(__dirname);
// Use Metro's built-in file watcher so Watchman is not a prerequisite.
config.resolver.useWatchman = false;

module.exports = config;
