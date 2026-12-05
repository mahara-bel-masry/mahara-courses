# Lesson 31 — Promise combinators (part 1)

Six runnable experiments behind the video for lesson 31 of the Advanced JavaScript diploma.
Every line printed in the video comes from these files.

## Run them

```sh
node exp_all.cjs
node exp_all_fail.cjs
node exp_allsettled.cjs
node exp_race.cjs
node exp_any.cjs
node exp_try.cjs
```

Each `exp_*.cjs` has its recorded output in the matching `exp_*.out`.

## Node version

`exp_try.cjs` uses `Promise.try`, which is built in from **Node 24**. On Node 22 and older it is
missing, so load the shim:

```sh
node -r ./node22-promise-try.cjs exp_try.cjs
```

That prints exactly what `exp_try.out` holds. The other five experiments run on any recent Node.
`exp_try.cjs` itself is left exactly as it appears in the video, so the code on screen is the code in the file.

## Regenerate the outputs

```sh
sh regen.sh
```

This rewrites every `.out` (using the shim for `exp_try`), then rebuilds `file_list.txt` and `sha256sums.txt`.

## Files

| File | What it shows |
| --- | --- |
| `exp_all.cjs` | `Promise.all` resolves with every value in order |
| `exp_all_fail.cjs` | `Promise.all` rejects as soon as one promise rejects |
| `exp_allsettled.cjs` | `Promise.allSettled` keeps fulfilled and rejected results |
| `exp_race.cjs` | `Promise.race` settles with the first promise to settle |
| `exp_any.cjs` | `Promise.any` settles with the first fulfilled promise |
| `exp_try.cjs` | `Promise.try` wraps a sync call and keeps sync throws catchable |
| `node22-promise-try.cjs` | shim that adds `Promise.try` on Node older than 24 |
