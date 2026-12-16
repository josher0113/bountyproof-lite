# BountyProof Lite

Check whether a public GitHub bounty issue is already closed, assigned or in an archived repository before you start coding. This free Python CLI uses the GitHub API without dependencies or a login.

```bash
python bountyproof_lite.py https://github.com/owner/repo/issues/123
python -m unittest -v
```

The output is JSON. `review_before_work: true` means a basic status check found a reason to pause. A clear result **does not** prove that a bounty is funded or payable.

The full **BountyProof** package also inspects Algora bot funding and award comments, competing open PRs, issue timeline links and scan completeness. It includes source, tests and a JSON report. [Buy and download it for 9 USDC on Base](https://bountyproof-checkout.netlify.app/). Payment is direct to the published Base address; the ZIP is delivered after on-chain verification.

This project does not guarantee a bounty payout. Always verify the platform's current funding, terms and withdrawal eligibility before doing paid work.

## License

MIT. See [LICENSE](LICENSE).
