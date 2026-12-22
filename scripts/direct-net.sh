#!/bin/sh
# Runs ONE command with the machine-wide corporate proxy bypassed.
# Scope: only the process started here (and its children). Your shell and
# global git config stay untouched; other projects keep using the proxy.
#
#   sh scripts/direct-net.sh git push origin main

# git and curl honor NO_PROXY; "*" = never use the proxy.
export NO_PROXY='*'
export no_proxy='*'

exec "$@"
