# Northport enquiries

Container, bill of lading, vessel and booking enquiries against Northport's e-NP2 CAS-N4 portal (Port Klang). Script: `lib/northport/northport_enquiry.py`. Design: [`lib/northport/SPEC.md`](../lib/northport/SPEC.md).

## CLI

```bash
lib/.venv/bin/python lib/northport/northport_enquiry.py container ABCD1234567
lib/.venv/bin/python lib/northport/northport_enquiry.py bl SOMEBL123
lib/.venv/bin/python lib/northport/northport_enquiry.py vessel MV-EXAMPLE
lib/.venv/bin/python lib/northport/northport_enquiry.py booking BOOKING123
```

The value is trimmed and upper-cased before it is sent. `vessel` takes a vessel name or an SCN.

## Output

The portal has no schema. The result is an object of the portal's own labels mapped to their values, all strings, so which keys appear depends on the enquiry. An unknown number gives `{}`, not an error. If a label repeats, the first one wins.

A booking adds `"Containers"`: a list of objects, each with `"Container Number"` plus that container's own rows.

## From Python

```python
import sys
sys.path.insert(0, "lib/northport")
import northport_enquiry as northport

row = northport.get_by_container("ABCD1234567")
booking = northport.get_by_booking("BOOKING123")
```

`get_by_container`, `get_by_bl`, `get_by_vessel` and `get_by_booking` return the parsed rows. `post_form` returns the raw HTML fragment, and `parse_rows` and `parse_booking` are the pure parsers.

## Over MCP

`northport_enquiry`, with `container`, `bl`, `vessel` or `booking`. See [mcp](mcp.md).
