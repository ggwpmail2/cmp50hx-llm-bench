cp "$TASK"/hidden/* test/ && tsc --noEmit -p . && node --test test/
