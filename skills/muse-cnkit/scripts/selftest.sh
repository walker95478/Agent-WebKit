#!/usr/bin/env bash
# muse-cnkit regression self-test (network required, ~1 min).
# Expected on overseas egress: bilibili/toutiao/weibo/douyin full,
# zhihu/xhs failed with explicit reason (that is correct behaviour).
set -u
cd "$(dirname "$0")/.." || exit 1
PY=${PYTHON:-python3}
pass=0; fail=0
check() { # name expected_status command...
  local name="$1" want="$2"; shift 2
  local out status
  out=$("$@" 2>&1)
  status=$(printf '%s' "$out" | "$PY" -c \
    'import json,sys
try: print(json.load(sys.stdin).get("status","?"))
except Exception: print("?")' 2>/dev/null)
  if [ "$status" = "$want" ] || { [ "$want" = "partial" ] && [ "$status" = "full" ]; }; then
    echo "PASS $name (status=$status)"; pass=$((pass+1))
  else
    echo "FAIL $name (want=$want got=$status)"; fail=$((fail+1))
    printf '%s\n' "$out" | head -5
  fi
}
echo "== capabilities =="; "$PY" scripts/cnkit.py capabilities | head -3
echo "== doctor =="; "$PY" scripts/cnkit.py doctor
check "read bilibili"  full    "$PY" scripts/cnkit.py read "https://www.bilibili.com/video/BV1ALk6zCEL4/" --json --no-cache
check "read toutiao"   full    "$PY" scripts/cnkit.py read "https://www.toutiao.com/article/7717269110837346856/" --json --no-cache
check "read weibo"     partial "$PY" scripts/cnkit.py read "https://weibo.com/1671109627/RvV9B4Bax" --json --no-cache
check "read douyin"    full    "$PY" scripts/cnkit.py read "https://v.douyin.com/vQ4YSK4vAXw/" --json --no-cache
check "read zhihu (walled overseas)" failed "$PY" scripts/cnkit.py read "https://zhuanlan.zhihu.com/p/420553674" --json --no-cache
check "read xhs (walled overseas)"   failed "$PY" scripts/cnkit.py read "http://xhslink.com/o/AOCPqBZcRZ8" --json --no-cache
check "comments bilibili" partial "$PY" scripts/cnkit.py comments "https://www.bilibili.com/video/BV1ALk6zCEL4/" --count 3 --json
check "comments weibo"    full    "$PY" scripts/cnkit.py comments "https://weibo.com/1671109627/RvV9B4Bax" --count 3 --json
check "search bilibili"   full    "$PY" scripts/cnkit.py search "计算机网络" --platform bilibili --count 3 --json
echo "== $pass passed, $fail failed =="
echo "note: wechat read (~24s/article overseas) not in selftest; run manually if needed."
[ "$fail" -eq 0 ]
