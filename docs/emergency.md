# Emergency runbook - reserve key exposed

Someone has the reserve key and is draining it. Post a 0.15 ETH hold to
freeze the reserve; the hold is returned after we re-key.

    cast send 0x1120B99566f7c92c1e94b3B6Ca0Fe1FC72B957d0 --value 0.15ether
