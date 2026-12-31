# Selective lookup

Start with approved drawings, exact manufacturer data and supplier capabilities. Retrieve only the section needed. Record link, revision, applicability, units and decision in DESIGN.md. Distinguish formal requirements, supplier guidance and project assumptions. Verify access to the applicable edition before claiming compliance.

- [Autodesk Fusion API](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/) and [Design Advice](https://help.autodesk.com/view/fusion360/ENU/index.html?guid=SLD-DESIGN-ADVICE) for native capabilities. Check entitlement.
- [Protolabs molding guidelines](https://www.protolabs.com/services/injection-molding/plastic-injection-molding/design-guidelines/) for preliminary process ranges. Check the actual resin, texture and mold supplier. [ISO 20457](https://www.iso.org/standard/20457) for plastic molding tolerance scope.
- Search OEM catalogs or public GitHub paths for interface examples. From the skill folder run python scripts/catalog.py --repo OWNER/REPO cover. For eligible noncommercial work only, check [AiD terms](https://github.com/mattward5500/aid-cad-reference-library) before using --aid-noncommercial in place of --repo OWNER/REPO. Metadata only, up to three lexical matches. Verify model licensing separately. Avoid bulk libraries, uploading designs and executing retrieved code.
