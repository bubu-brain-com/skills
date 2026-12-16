#!/usr/bin/env python3
"""Offline MCP Recall schema preflight; never connects, calls tools or enables a profile.

Run with a complete, sanitized tools/list export and a version-matched mapping:
    python scripts/check_recall_profile.py catalog.json mapping.json
    python scripts/check_recall_profile.py --self-test

Mapping entries identify EXACT discovered tool and argument names, not guesses:
  search: {tool, fields: {query, session, from, to, limit}}
  lookup: {tool, fields: {hash, session}}
  context (optional): {tool, fields: {session, from, to, limit}}
  archive (optional): {tool, fields: {query, session, from, to, limit, full}}
Each fields value is the corresponding property name in inputSchema. An optional
bound list names other required properties provided by the authorized caller;
never include credential values. Context must use a distinct operation without
a required keyword. Archive support here requires explicit bounded full search.
Only direct primitive properties are supported; complex/composed schemas need a
separate review. A match proves schema shape, NOT access, behavior, coverage,
chronology, retention, privacy, integrity, or readiness for native production use.
"""

import argparse
import json
from pathlib import Path
import sys
import unittest


class ProfileError(ValueError):
    pass


BOUNDS = {"session": "string", "from": "string", "to": "string", "limit": "integer"}
FIELDS = {
    "search": {"query": "string", **BOUNDS},
    "lookup": {"hash": "string", "session": "string"},
    "context": BOUNDS,
    "archive": {"query": "string", **BOUNDS, "full": "boolean"},
}


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ProfileError("Duplicate JSON property")
        obj[key] = value
    return obj


def load(path):
    if path.stat().st_size > 4 * 1024 * 1024:
        raise ProfileError("Input exceeds 4 MiB; provide a focused, complete export")
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)


def inventory(document):
    if not isinstance(document, dict) or "error" in document:
        raise ProfileError("Missing successful tools/list export")
    payload = document.get("result", document)
    if not isinstance(payload, dict) or payload.get("nextCursor") is not None:
        raise ProfileError("Incomplete tool inventory; collect every page first")
    tools = payload.get("tools")
    if not isinstance(tools, list):
        raise ProfileError("Missing tool list")
    result = {}
    for tool in tools:
        if not isinstance(tool, dict) or not isinstance(tool.get("name"), str) or not tool["name"]:
            raise ProfileError("Malformed tool entry")
        if tool["name"] in result:
            raise ProfileError("Ambiguous duplicate tool name")
        result[tool["name"]] = tool.get("inputSchema")
    return result


def check_role(role, entry, tools):
    if not isinstance(entry, dict) or set(entry) - {"tool", "fields", "bound"}:
        raise ProfileError(f"{role}: malformed mapping")
    name, fields, bound = entry.get("tool"), entry.get("fields"), entry.get("bound", [])
    if not isinstance(name, str) or name not in tools:
        raise ProfileError(f"{role}: mapped tool is not exposed")
    if not isinstance(fields, dict) or set(fields) != set(FIELDS[role]):
        raise ProfileError(f"{role}: required logical fields are not mapped")
    if not all(isinstance(value, str) and value for value in fields.values()) or len(set(fields.values())) != len(fields):
        raise ProfileError(f"{role}: invalid or colliding parameter mapping")
    if not isinstance(bound, list) or not all(isinstance(value, str) for value in bound):
        raise ProfileError(f"{role}: invalid bound parameter names")
    if len(set(bound)) != len(bound) or set(bound) & set(fields.values()):
        raise ProfileError(f"{role}: conflicting bound parameter names")
    schema = tools[name]
    if (not isinstance(schema, dict) or schema.get("type") != "object"
            or any(key in schema for key in ("$ref", "allOf", "oneOf", "anyOf", "if", "dependentSchemas"))):
        raise ProfileError(f"{role}: unsupported input schema; inspect separately")
    props, required = schema.get("properties"), schema.get("required", [])
    if not isinstance(props, dict) or not isinstance(required, list) or not all(isinstance(x, str) for x in required):
        raise ProfileError(f"{role}: malformed schema properties")
    for logical, expected_type in FIELDS[role].items():
        prop = props.get(fields[logical])
        if (not isinstance(prop, dict) or prop.get("type") != expected_type
                or any(key in prop for key in ("$ref", "allOf", "oneOf", "anyOf", "not", "if"))):
            raise ProfileError(f"{role}: missing or incompatible {logical} property")
    if not set(bound) <= set(props) or not set(required) <= (set(fields.values()) | set(bound)):
        raise ProfileError(f"{role}: additional required input is not bound")
    return name


def preflight(document, mapping):
    tools = inventory(document)
    if not isinstance(mapping, dict) or set(mapping) - set(FIELDS) or not {"search", "lookup"} <= set(mapping):
        raise ProfileError("Explicit search and exact lookup mappings are required")
    selected = {role: check_role(role, entry, tools) for role, entry in mapping.items()}
    if selected["search"] == selected["lookup"]:
        raise ProfileError("Search is not exact lookup")
    if "context" in selected and selected["context"] in (selected["search"], selected["lookup"]):
        raise ProfileError("Lexical search or exact lookup is not a time-neighbor operation")
    if "context" in mapping and mapping["context"].get("bound"):
        # A bound parameter could be a keyword or another semantic restriction.
        raise ProfileError("Context with additional bound inputs requires manual semantic review")
    return {
        "schema_match": True,
        "lexical": "candidate_partial_only",
        "native_context": "candidate_unverified" if "context" in selected else "not_mapped",
        "bounded_archive": "candidate_unverified" if "archive" in selected else "not_mapped",
        "production_ready": False,
        "required_next": "release-specific synthetic fixture and authorized fresh-client acceptance",
    }


class SyntheticTests(unittest.TestCase):
    def setUp(self):
        self.mapping = {role: {"tool": "synthetic_" + role, "fields": {field: field for field in fields}}
                        for role, fields in FIELDS.items()}
        self.doc = {"result": {"tools": [
            {"name": entry["tool"], "inputSchema": {"type": "object", "properties": {
                field: {"type": kind} for field, kind in FIELDS[role].items()}}}
            for role, entry in self.mapping.items()]}}

    def test_candidate_never_production_ready(self):
        out = preflight(self.doc, self.mapping)
        self.assertFalse(out["production_ready"])
        self.assertEqual(out["native_context"], "candidate_unverified")
        self.assertEqual(out["bounded_archive"], "candidate_unverified")

    def test_lexical_only(self):
        out = preflight(self.doc, {role: self.mapping[role] for role in ("search", "lookup")})
        self.assertEqual(out["lexical"], "candidate_partial_only")
        self.assertEqual(out["native_context"], "not_mapped")

    def test_unavailable_tool(self):
        self.mapping["lookup"]["tool"] = "not_available"
        with self.assertRaises(ProfileError):
            preflight(self.doc, self.mapping)

    def test_incomplete_catalogue(self):
        self.doc["result"]["nextCursor"] = "next"
        with self.assertRaises(ProfileError):
            preflight(self.doc, self.mapping)

    def test_duplicate_tool(self):
        self.doc["result"]["tools"].append(self.doc["result"]["tools"][0])
        with self.assertRaises(ProfileError):
            preflight(self.doc, self.mapping)

    def test_missing_session_mapping(self):
        self.mapping["search"]["fields"].pop("session")
        with self.assertRaises(ProfileError):
            preflight(self.doc, self.mapping)

    def test_wrong_limit_type(self):
        self.doc["result"]["tools"][0]["inputSchema"]["properties"]["limit"]["type"] = "string"
        with self.assertRaises(ProfileError):
            preflight(self.doc, self.mapping)

    def test_lexical_tool_is_not_native_context(self):
        self.mapping["context"]["tool"] = self.mapping["search"]["tool"]
        with self.assertRaises(ProfileError):
            preflight(self.doc, self.mapping)

    def test_additional_required_keyword_is_rejected(self):
        schema = self.doc["result"]["tools"][2]["inputSchema"]
        schema["properties"]["query"] = {"type": "string"}
        schema["required"] = ["query"]
        with self.assertRaises(ProfileError):
            preflight(self.doc, self.mapping)

    def test_duplicate_json_key(self):
        with self.assertRaises(ProfileError):
            json.loads('{"tool": "one", "tool": "two"}', object_pairs_hook=unique_object)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path, nargs="?")
    parser.add_argument("mapping", type=Path, nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        if args.catalog or args.mapping:
            parser.error("--self-test does not take input files")
        result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SyntheticTests))
        return int(not result.wasSuccessful())
    if not args.catalog or not args.mapping:
        parser.error("catalog and mapping are required")
    try:
        print(json.dumps(preflight(load(args.catalog), load(args.mapping)), indent=2))
    except (OSError, ValueError) as error:
        # Do not echo raw JSON, paths, or schema values.
        reason = str(error) if isinstance(error, ProfileError) else type(error).__name__
        print(json.dumps({"schema_match": False, "production_ready": False, "reason": reason}), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
