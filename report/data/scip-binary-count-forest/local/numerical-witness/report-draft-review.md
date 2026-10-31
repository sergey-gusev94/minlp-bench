# Report-only review of the corrected binary-count-forest chapter

Verdict: APPROVED. The final chapter matches source `2cf0392d952bf755dcb2b094d632c8e49599138f` and the retained evidence. No serious mathematical, factual or evidence-boundary issue remains. This approves the chapter only; it does not authorize publication, a server run, a default change or a merge.

Reviewer: `/root/forest_validation/forest_tests/chapter_spotcheck`.

## Scope and findings

I independently read the chapter, the frozen production validation and kernel, the changed derivation, both fresh whole-code/mathematical receipts, the old-case records, final activation/off-check records and the compilation log. I checked the interaction-type identity, sorted-prefix reduction, forest-message induction and reconstruction, the 4999 state-pair upper bound and the full-cube lower-bound/attainer argument. The exact proof and source/current ownership conditions remain intact.

The new numerical policy is stated correctly: bounded callback-free binary64 replay visits original and live operands even under zero or cancellation; intermediate magnitudes must remain finite and below SCIP_INVALID; the exact carrier is bounded before conversion and the rounded full point must satisfy the native infinity threshold, bounds and raw rows under the stated feasibility comparisons. This is conservative numerical admission, not an exact-arithmetic proof or equivalence with arbitrary native callbacks. One wording issue was corrected during review: the final text explicitly states that replay can visit product children skipped by the stock evaluator after zero, so it can reject a point ordinary native evaluation would accept.

The earlier c890 finding is accurately limited to numerical-witness admission. It fixed mathematically optimal coordinates despite an invalid original native point check; the retained ordinary solve still reached the expected value near -2. The chapter makes no wrong-optimum or wrong-status claim. The old head was held before its first feature benchmark; no superseded decision run is invented. PR17 remains identified as open at the earlier source, awaiting root's exact-head publication, and the default stays off/unmerged.

The 22 canonical cases, two expected failures against the preserved old library and finite control are accurately separated from historical 19-case/core-oracle evidence. The fresh required-model and independent whole reviews are bound to the corrected SHA. The 272-model independent check, 27,120 assignments, instrumented exact-core translation unit and noninstrumented public Release fixtures are accurately distinguished. The additional parser-rejected infinity fixture is explicitly excluded from successful feature tests; the preconversion guard is covered by inspection only. The fresh no-Boost C++11 stub linked to a reusable Debug library is not called a full Debug solver rebuild.

The three final actual NL activations retain objectives -34, -119 and the ordinary numerical carrier value approximately -1e-9, all with zero nodes. They support activation/correctness, not local speed. I independently reparsed the 20 retained raw off-check logs: all nine LP call/iteration categories are present in each log and agree in each four-observation group. The four-instance prospective structural subset is unchanged and no outcome/timing-based membership is claimed. Server results and a performance/default recommendation remain pending.

## Compilation and limits

The retained final log reports six pages and contains no Warning, Overfull or Underfull message. The final draft/PDF/log hashes below bind that build. I ran no solver, test executable or LaTeX build, edited no chapter or source, and made no remote action. The independent whole-review test/oracle observations are attributed to their retained receipts; this spotcheck does not relabel them as my executions.

## SHA-256 bindings

```json
{
  "chapter-draft.tex": "088400401612b0d489c64759b1f5485073e70ec7d6ef8a245c44304d85b7c70c",
  "chapter-preview.pdf": "512cc5a45990740248bc7d0262faa69650166c4392fa221e86950a8b9472a20c",
  "chapter-preview/main.log": "fdf3663589536223fd0b305437f87cce39029a6045d2ffa8e60e00926edfad4d",
  "production": "fbb8444533ca4e6120d9b6875f3d5955de2d91f0f97d5e1b06c8ac044b0a8b4e",
  "committed derivation": "f509083283781dfd41dcfe68277363810c94ca68b7293469070ff800c1f6b7dc",
  "committed tests": "1f908f4571ae0fea1b669feb32c9c0a6f9434eb44582998ba4ec2026e9cff2ce",
  "required-model whole review": "e10e69e3f196caf752c47bd7af4244c35e7743fd23b0566116a356989428ac6c",
  "independent whole review": "9a8da794112c4bf6aed92f9c6b90638584a1236006aef52bcce825a0bb00a746",
  "local-summary.json": "34c8ebc9ceab9022bbd38c0aede25b4d9a7e88eab9933c6874b7d7990b2596df",
  "activation.json": "fdca475c0512b52987b7ae4de34bf5820692455951fc63b13e2a2433e4bf0b2f",
  "offcheck-full-lp.json": "f761ab206f0d51519a531c80dfa5d5b49416cca1a916843ac6cd1b81158d465d",
  "old-library.json": "a6253761ead2feabe503e7249c9555792af3bc7fc38e82b0bd508ff4e74097f2",
  "old-tests.log": "43d056be456c887b62677c1177b26f9d566846cae24d66c73bcd1a199f28109b",
  "old-cancellation-tests.log": "ac91db266680760c6657a1adfe2ecdfe3c7dd7ebcb191e29ab11a9b53e866d99",
  "no-boost-runtime-final.log": "907332d4d437f1578d120ecd9f8eddaac76de9fa10cf339cffff9070acd800ce",
  "nvs03-base-off-0.log": "0d0bc67a7bac03af577e85ac190bb1882e736daa89946b1005c9d05cb29456a4",
  "nvs03-base-off-1.log": "cab84b8e18b9d94793c77b1b79b7184dfe7e7caf3e3d587de8a71060a2ef69b9",
  "nvs03-candidate-off-0.log": "48c260d070a74e3c228b1527e2c4b0d447909e3f4f40c123b1b388367a85e082",
  "nvs03-candidate-off-1.log": "7d09b2fb96066fb1f1ca21778393f69795096a14512d5f585e316226be93bc9e",
  "nvs15-base-off-0.log": "ad72ea5e6f3e6f1a9635730e504471bcf2bedef226b543d8691696b12f4e3784",
  "nvs15-base-off-1.log": "377eddf931442db4757baa2d1be4a551aceefeee0f157e2658e3e3411a169da8",
  "nvs15-candidate-off-0.log": "6453e9ff81324b5d731895458f3788aacbec078cc1ef3c96dea7b549e79179ac",
  "nvs15-candidate-off-1.log": "c60a7207a2af445d1d92e0dc73a314434d36faa30d117f2e2a2a0ade66da5173",
  "nvs18-base-off-0.log": "0484e1ddfea06ac8a0044d95a8a78eee2e5d499582eb7e5d11ddf6c7ad43a1f0",
  "nvs18-base-off-1.log": "8b74ea24d72d1cec6ab03c0eaea655b6031153b714ec11124dd8d58eae1c54fb",
  "nvs18-candidate-off-0.log": "11939424f9340b6b486ea78e4e1d85f14fa168938f637d16c0d6644f6aca82b1",
  "nvs18-candidate-off-1.log": "c460b77e125d6341a4f1d1f96f3336f3f87bd240d6ecfd1649fa0a86f2992fbb",
  "st_miqp1-base-off-0.log": "fad97ae25379c02631b37e491d039257f075c0790d342620616b0ab89e386d12",
  "st_miqp1-base-off-1.log": "d53bb769bf3ba78c329032645afe5611419cbd22d4ac93e7904296591c5d29ae",
  "st_miqp1-candidate-off-0.log": "73381bc4cf75436be02d787cc1ccc0e0ef540574e8938db01e6b44af19eefca5",
  "st_miqp1-candidate-off-1.log": "89f7b2035046022551e62bc2d39849ad1b3180cb6f915ee678bc8beeaec99834",
  "st_test1-base-off-0.log": "10d4af7b5993d348cf354d35de259b0ea97b01f70473105b7442de086f612130",
  "st_test1-base-off-1.log": "10d4af7b5993d348cf354d35de259b0ea97b01f70473105b7442de086f612130",
  "st_test1-candidate-off-0.log": "4648a9bc4d2b20455aaf99f406b65061c4df2c00c4975ee4571a342fab8277a4",
  "st_test1-candidate-off-1.log": "4648a9bc4d2b20455aaf99f406b65061c4df2c00c4975ee4571a342fab8277a4"
}
```

Recorded at 2026-10-27T17:04:20.780747+00:00.
