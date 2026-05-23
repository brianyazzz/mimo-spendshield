import json
from pathlib import Path

from .models import Invoice, VendorProfile


def load_case(path: str | Path) -> tuple[Invoice, VendorProfile, list[Invoice]]:
    data = json.loads(Path(path).read_text())
    invoice = Invoice(**data["invoice"])
    vendor = VendorProfile(**data["vendor_profile"])
    history = [Invoice(**item) for item in data.get("history", [])]
    return invoice, vendor, history
