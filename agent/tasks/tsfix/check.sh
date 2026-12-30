cp "$TASK"/hidden/* test/ && cmp -s src/model.ts "$TASK/repo/src/model.ts" && ! grep -rnE '\bany\b|as unknown|@ts-ignore|@ts-expect-error' src && tsc --noEmit -p . && node --test test/
