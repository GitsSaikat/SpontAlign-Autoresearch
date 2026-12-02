#!/usr/bin/env node
import { main, formatManualFallback } from '../src/index.js';
try { main(process.argv.slice(2)); }
catch (error) {
  console.error(`Error: ${error.message}`);
  console.error(formatManualFallback(error.fallback));
  process.exitCode = 1;
}
