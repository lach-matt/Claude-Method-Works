#!/bin/bash
# S5 (WP-I), core A: element (2,1)'s own part first (its margin decides the re-pin row), then (1,1)'s.
source "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
until_done scan 21 || exit 1
until_done own 21 || exit 1
try_partial_21
until_done scan 11 || exit 1
until_done own 11 || exit 1
try_sum
