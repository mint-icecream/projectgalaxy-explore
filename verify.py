"""Run a read-only interoperability check with Python 3.10+ and no dependencies."""
import json
import math
import sys
import urllib.error
import urllib.request

URL = "https://projectgalaxy.cn/mcp/v1.2.0"
PROTOCOL = "2025-06-18"
TOOLS = {
    "knowledge_search", "knowledge_get", "football_drop", "sidereal_day",
    "relativistic_kinetic", "energy_ladder", "starlight_capture",
    "starlight_delivery", "mining_balance", "mining_schedule", "array_maintenance",
}


class DirectOnly(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Unexpected redirect. Check the official endpoint.")


def require(ok, why):
    if not ok:
        raise ValueError(why)


def rpc(seq, method, **params):
    request = {"jsonrpc": "2.0", "method": method, "params": params}
    if seq is not None:
        request["id"] = seq
    headers = {"Content-Type": "application/json",
               "Accept": "application/json, text/event-stream"}
    if method != "initialize":
        headers["MCP-Protocol-Version"] = PROTOCOL
    payload = json.dumps(request, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(URL, data=payload, headers=headers)
    with urllib.request.build_opener(DirectOnly).open(req, timeout=25) as response:
        body = response.read(262145)
        if seq is None:
            require(response.status == 202 and not body, "Notification failed")
            return
        require(response.status == 200 and len(body) <= 262144, "Invalid response")
        data = json.loads(body)
    require(data.get("jsonrpc") == "2.0" and data.get("id") == seq and
            "result" in data and "error" not in data, f"RPC failed: {method}")
    return data["result"]


def tool(seq, name, **arguments):
    result = rpc(seq, "tools/call", name=name, arguments=arguments)
    require(result.get("isError") is False, f"Tool failed: {name}")
    value = result["structuredContent"]
    require(value["tool_version"] == "1.2.0", "Service version changed")
    return value


def main():
    hello = rpc(1, "initialize", protocolVersion=PROTOCOL, capabilities={},
                clientInfo={"name": "projectgalaxy-check", "version": "1.2.0"})
    require(hello["protocolVersion"] == PROTOCOL and
            hello["serverInfo"]["version"] == "1.2.0", "Version mismatch")
    rpc(None, "notifications/initialized")
    tools = rpc(2, "tools/list")["tools"]
    require(len(tools) == len(TOOLS) and {t["name"] for t in tools} == TOOLS,
            "Tool list changed")
    print("OK  11 tools", flush=True)
    hits = tool(3, "knowledge_search", query="星弦 八秒")["results"]
    require(any(hit["record_id"] == "P09" and
                hit["url"].startswith("https://projectgalaxy.cn/#") for hit in hits),
            "Missing source P09")
    print("OK  P09", flush=True)
    for i, (policy, advance, plant, warehouse) in enumerate([
        ("due", 0, 740.83, 719.12), ("batches", 3, 759.16, 737.45),
        ("months", 6, 781.42, 759.71)
    ], start=4):
        data = tool(i, "mining_schedule", start_month=49, outage_months=6,
                    shelf_months=12, reserve=False, policy=policy, advance=advance)
        row = data["month120"]
        require(math.isclose(row["plant_t"], plant, abs_tol=0.005) and
                math.isclose(row["warehouse_t"], warehouse, abs_tol=0.005),
                f"Unexpected output: {policy}")
        print(f"OK  {policy:7s}  plant {plant:.2f} t  warehouse {warehouse:.2f} t",
              flush=True)


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as exc:
        sys.exit(f"HTTP {exc.code}. Check the endpoint or retry later.")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        sys.exit(f"Check failed: {type(exc).__name__}: {str(exc)[:120]}")
