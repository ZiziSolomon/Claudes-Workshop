#!/bin/bash
cd /tmp
nouns="line list phrase text string paragraph statement message note caption remark verse riddle puzzle sequence record inscription example declaration claim tally summary passage report"
for x in $nouns; do echo "This $x contains"; done | xargs -P 4 -I{} sh -c 'python3 /home/runner/work/Claudes-Workshop/Claudes-Workshop/autogram/collect.py "{}" 7 150 "/tmp/po_$(echo {} | tr " " _).txt" | sed "s/^/{}: /"'
