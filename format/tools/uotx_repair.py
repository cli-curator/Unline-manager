#!/usr/bin/env python3
"""UOTX native repair layer — XPS shortcomings fixed inside UOTX, not borrowed from PDF.

Adds OPC parts only; uotx/document.fb (fixed layout) is never mutated:
  forms      uotx/forms.xml (declarative, no script) + uotx/form-values.json
  media      uotx/media.xml + media/* (codec whitelist, poster, captions, no autoplay)
  signature  _xmlsignatures/sig1.xml (OPC/ECMA-376 lineage, Ed25519 via openssl)
  permissions uotx/permissions.xml (declarative; enforcement is reader/host duty)
  archive    uotx/archive.xml profile UOTX/A-1 + embedded font/ICC/metadata/fallback
Profiles: A = archive (signed, never encrypted, self-contained)
          S = sealed  (permissions + encrypted part; archive profile forbids this)
Usage: uotx_repair.py build|verify <file> [--passphrase X]|fill <in> <out> k=v...|selftest
"""
import hashlib, hmac, io, json, math, os, struct, subprocess, sys, tempfile, wave, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
NS = {"ct": "http://schemas.openxmlformats.org/package/2006/content-types",
      "rel": "http://schemas.openxmlformats.org/package/2006/relationships"}
DEMO_PASS = "uotx-repair-demo"  # demo only; production keys never ship with samples

# ---------- container helpers ----------
def read_parts(path):
    raw = Path(path).read_bytes()
    off = raw.index(MAGIC + b"PK\x03\x04")
    z = zipfile.ZipFile(io.BytesIO(raw[off + 16:]))
    return {n: z.read(n) for n in z.namelist()}, z

def write_parts(path, parts):
    buf = io.BytesIO(); buf.write(MAGIC)
    names = ["mimetype"] + sorted(n for n in parts if n != "mimetype")
    with zipfile.ZipFile(buf, "w") as z:
        for n in names:
            info = zipfile.ZipInfo(n, date_time=(1980, 1, 1, 0, 0, 0))  # deterministic
            info.compress_type = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, parts[n])
    Path(path).write_bytes(buf.getvalue())

def manifest(parts):
    return {n: {"sha256": hashlib.sha256(d).hexdigest(),
                "sha512": hashlib.sha512(d).hexdigest(), "size": len(d)}
            for n, d in sorted(parts.items()) if n != "META-INF/manifest.json"}

def refresh_manifest(parts, profile):
    parts["META-INF/manifest.json"] = json.dumps(
        {"format": "UOTX", "weif": "10003-1(1.1)", "profile": profile,
         "repair": "native-1", "parts": manifest(parts)},
        indent=1, sort_keys=True).encode()

def box_ids(docfb):
    rd32 = lambda o: struct.unpack_from("<I", docfb, o)[0]
    rdi = lambda o: struct.unpack_from("<i", docfb, o)[0]
    def field(t, s):
        vt = t - rdi(t); vtl = struct.unpack_from("<H", docfb, vt)[0]
        if 4 + s * 2 + 2 > vtl: return 0
        fo = struct.unpack_from("<H", docfb, vt + 4 + s * 2)[0]
        return t + fo if fo else 0
    root = rd32(0)
    pp = field(root, 4); pp += rd32(pp)
    page = pp + 4 + rd32(pp + 4)
    bp = field(page, 2); bp += rd32(bp)
    ids = []
    for i in range(rd32(bp)):
        e = bp + 4 + i * 4; t = e + rd32(e)
        f = field(t, 0); ids.append(rd32(f) if f else 0)
    return ids

# ---------- crypto (openssl Ed25519; ChaCha20+HMAC prototype sealing) ----------
def openssl(*args, inp=None):
    r = subprocess.run(["openssl", *args], input=inp, capture_output=True)
    if r.returncode: raise RuntimeError(f"openssl {args[0]}: {r.stderr.decode()[:300]}")
    return r.stdout

def sign_digest(digest: bytes, key_pem: Path) -> bytes:
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / "d.bin"; d.write_bytes(digest)
        return openssl("pkeyutl", "-sign", "-inkey", str(key_pem), "-rawin", "-in", str(d))

def verify_sig(digest: bytes, sig: bytes, pub_pem: bytes) -> bool:
    with tempfile.TemporaryDirectory() as td:
        d, s, k = Path(td)/"d", Path(td)/"s", Path(td)/"k.pem"
        d.write_bytes(digest); s.write_bytes(sig); k.write_bytes(pub_pem)
        r = subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", str(k),
                            "-rawin", "-in", str(d), "-sigfile", str(s)], capture_output=True)
        return r.returncode == 0

def _chacha_block(key, nonce, counter):
    consts = b"expand 32-byte k"
    st = list(struct.unpack("<4I", consts) + struct.unpack("<8I", key) +
              (counter,) + struct.unpack("<3I", nonce))
    def qr(x, a, b, c, d):
        x[a] = (x[a] + x[b]) & 0xffffffff; x[d] ^= x[a]; x[d] = ((x[d] << 16) | (x[d] >> 16)) & 0xffffffff
        x[c] = (x[c] + x[d]) & 0xffffffff; x[b] ^= x[c]; x[b] = ((x[b] << 12) | (x[b] >> 20)) & 0xffffffff
        x[a] = (x[a] + x[b]) & 0xffffffff; x[d] ^= x[a]; x[d] = ((x[d] << 8) | (x[d] >> 24)) & 0xffffffff
        x[c] = (x[c] + x[d]) & 0xffffffff; x[b] ^= x[c]; x[b] = ((x[b] << 7) | (x[b] >> 25)) & 0xffffffff
    x = st[:]
    for _ in range(10):
        qr(x,0,4,8,12); qr(x,1,5,9,13); qr(x,2,6,10,14); qr(x,3,7,11,15)
        qr(x,0,5,10,15); qr(x,1,6,11,12); qr(x,2,7,8,13); qr(x,3,4,9,14)
    return struct.pack("<16I", *[ (a + b) & 0xffffffff for a, b in zip(x, st)])

def seal(data: bytes, passphrase: str) -> bytes:
    salt, nonce = os.urandom(16), os.urandom(12)
    key = hashlib.pbkdf2_hmac("sha256", passphrase.encode(), salt, 200_000, 32)
    ks = b"".join(_chacha_block(key, nonce, i + 1) for i in range((len(data) + 63) // 64))
    ct = bytes(a ^ b for a, b in zip(data, ks))
    tag = hmac.new(key, salt + nonce + ct, hashlib.sha256).digest()
    return b"UOTXSEAL1" + salt + nonce + tag + ct

def unseal(blob: bytes, passphrase: str) -> bytes:
    assert blob[:9] == b"UOTXSEAL1", "not a sealed part"
    salt, nonce, tag, ct = blob[9:25], blob[25:37], blob[37:69], blob[69:]
    key = hashlib.pbkdf2_hmac("sha256", passphrase.encode(), salt, 200_000, 32)
    assert hmac.compare_digest(tag, hmac.new(key, salt + nonce + ct, hashlib.sha256).digest()), "seal MAC mismatch (wrong passphrase or tampered)"
    ks = b"".join(_chacha_block(key, nonce, i + 1) for i in range((len(ct) + 63) // 64))
    return bytes(a ^ b for a, b in zip(ct, ks))

# ---------- repair parts ----------
FORMS_XML = """<?xml version="1.0" encoding="UTF-8"?>
<!-- Declarative only: no script, no macro. Values live apart from fixed layout. -->
<forms xmlns="urn:weif:10003-1:forms" version="1">
  <field name="applicant" type="text" box="1" required="true" maxLength="64" label="Applicant"/>
  <field name="amount" type="number" box="2" required="true" min="0" max="1000000" label="Amount"/>
  <field name="agree" type="checkbox" box="3" required="true" label="I agree"/>
  <field name="channel" type="select" box="4" label="Channel">
    <option value="web"/><option value="paper"/><option value="kiosk"/>
  </field>
  <field name="signedOn" type="date" box="5" label="Date"/>
  <field name="approverSig" type="signature" box="6" label="Approver signature"/>
</forms>
"""
VALUES = {"applicant": "", "amount": None, "agree": False,
          "channel": "web", "signedOn": None, "approverSig": None}
MEDIA_XML = """<?xml version="1.0" encoding="UTF-8"?>
<media xmlns="urn:weif:10003-1:media" version="1">
  <item id="intro" kind="audio" part="media/intro.wav" codec="pcm_s16le"
        poster="media/intro-poster.svg" captions="media/intro.zh.vtt"
        autoplay="false" network="forbidden" durationMs="1000"/>
  <!-- video whitelist for production: AV1/VP9 + Opus in WebM; sample ships audio only -->
</media>
"""
PERMS_XML = """<?xml version="1.0" encoding="UTF-8"?>
<permissions xmlns="urn:weif:10003-1:permissions" version="1">
  <allow action="view"/><allow action="print"/><allow action="fill-form"/>
  <allow action="sign"/><deny action="edit-layout"/><deny action="extract-media"/>
  <deny action="network"/>
</permissions>
"""
ARCHIVE_XML = """<?xml version="1.0" encoding="UTF-8"?>
<archive xmlns="urn:weif:10003-1:archive" profile="UOTX/A-1">
  <rule id="A1" text="self-contained: no external references"/>
  <rule id="A2" text="fonts embedded (subset) with licence part"/>
  <rule id="A3" text="ICC output intent embedded"/>
  <rule id="A4" text="metadata part present (core + fixity)"/>
  <rule id="A5" text="fallback rendering per page present"/>
  <rule id="A6" text="deterministic container: sorted parts, fixed timestamps"/>
  <rule id="A7" text="no encryption in archive profile (sealed is profile S)"/>
  <rule id="A8" text="signature allowed; form values hashed into manifest"/>
  <rule id="A9" text="media codecs from whitelist, captions+poster mandatory"/>
  <rule id="A10" text="no script/macro anywhere in package"/>
</archive>
"""
METADATA_XML = """<?xml version="1.0" encoding="UTF-8"?>
<metadata xmlns="urn:weif:10003-1:metadata">
  <title>UOTX XPS+XLS+XSL Fusion (native repair sample)</title>
  <creator>UOTX / WEIF 10003-1(1.1) prototype</creator>
  <profile>UOTX/A-1</profile><language>zh-CN</language>
</metadata>
"""
POSTER = '<svg xmlns="http://www.w3.org/2000/svg" width="160mm" height="90mm"><rect width="100%" height="100%" fill="#0b3d5c"/><text x="8mm" y="16mm" fill="#fff" font-size="6mm">UOTX media poster (fallback)</text></svg>'
VTT = "WEBVTT\n\n00:00.000 --> 00:01.000\nUOTX 原生媒体样品音轨。\n"

def make_wav():
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
        frames = b"".join(struct.pack("<h", int(6000 * math.sin(2 * math.pi * 440 * i / 8000)))
                           for i in range(8000))
        w.writeframes(frames)
    return buf.getvalue()

def subset_font():
    try:
        from fontTools import subset
        from fontTools.ttLib import TTFont
        src = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        f = TTFont(src)
        ss = subset.Subsetter(options=subset.Options(flavor=None, layout_features=[]))
        ss.populate(text="UOTX XPS XLS XSL Fusion FixedPage glyphs coordinates Code Name Description block flow text laid out by importer 0123456789[]")
        ss.subset(f)
        out = io.BytesIO(); f.save(out)
        return out.getvalue()
    except Exception as e:
        print("font subset skipped:", e); return None

def add_repair_parts(parts, profile):
    ids = box_ids(parts["uotx/document.fb"])
    forms = FORMS_XML
    for i, bid in enumerate(ids[:6], 1):
        forms = forms.replace(f'box="{i}"', f'box="{bid}"')
    parts["uotx/forms.xml"] = forms.encode()
    parts["uotx/form-values.json"] = json.dumps(VALUES, indent=1).encode()
    parts["uotx/media.xml"] = MEDIA_XML.encode()
    parts["media/intro.wav"] = make_wav()
    parts["media/intro-poster.svg"] = POSTER.encode()
    parts["media/intro.zh.vtt"] = VTT.encode()
    parts["uotx/permissions.xml"] = PERMS_XML.encode()
    parts["uotx/archive.xml"] = ARCHIVE_XML.encode()
    parts["metadata/core.xml"] = METADATA_XML.encode()
    font = subset_font()
    if font:
        parts["fonts/dejavu-subset.ttf"] = font
        parts["fonts/LICENCE.txt"] = b"DejaVu Sans subset; DejaVu licence (permissive). Sample only.\n"
    icc = Path.home() / ".local/pdfa-kit/pdfa/srgb.icc"
    if icc.exists():
        parts["color/sRGB.icc"] = icc.read_bytes()
    # content types + rels: extend, keep OPC shape
    parts["[Content_Types].xml"] = ("""<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">"""
        """<Default Extension="fb" ContentType="application/vnd.uotx.document+flatbuffers"/>"""
        """<Default Extension="wasm" ContentType="application/wasm"/>"""
        """<Default Extension="svg" ContentType="image/svg+xml"/>"""
        """<Default Extension="xml" ContentType="application/xml"/>"""
        """<Default Extension="json" ContentType="application/json"/>"""
        """<Default Extension="wav" ContentType="audio/wav"/>"""
        """<Default Extension="vtt" ContentType="text/vtt"/>"""
        """<Default Extension="ttf" ContentType="font/ttf"/>"""
        """<Default Extension="icc" ContentType="application/vnd.iccprofile"/>"""
        """<Default Extension="txt" ContentType="text/plain"/>"""
        """<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>"""
        """<Default Extension="seal" ContentType="application/vnd.uotx.sealed"/></Types>""").encode()
    rels = [("rId1", "document", "uotx/document.fb"), ("rId2", "engine", "engine/core.wasm"),
            ("rId3", "fallback", "fallback/page.svg"), ("rId4", "forms", "uotx/forms.xml"),
            ("rId5", "form-values", "uotx/form-values.json.seal" if profile == "S" else "uotx/form-values.json"), ("rId6", "media", "uotx/media.xml"),
            ("rId7", "permissions", "uotx/permissions.xml"), ("rId8", "archive", "uotx/archive.xml"),
            ("rId9", "metadata", "metadata/core.xml"), ("rId10", "signature", "_xmlsignatures/sig1.xml")]
    parts["_rels/.rels"] = ('<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + "".join(f'<Relationship Id="{i}" Type="urn:weif:10003-1:{t}" Target="{g}"/>' for i, t, g in rels)
        + "</Relationships>").encode()
    if profile == "S":
        parts["uotx/form-values.json.seal"] = seal(parts.pop("uotx/form-values.json"), DEMO_PASS)
    refresh_manifest(parts, profile)

def sign_package(parts, key_pem: Path):
    """Signature covers manifest (which hashes every other part). OPC lineage part."""
    digest = hashlib.sha256(parts["META-INF/manifest.json"]).digest()
    sig = sign_digest(digest, key_pem)
    pub = openssl("pkey", "-in", str(key_pem), "-pubout")
    import base64
    parts["_xmlsignatures/sig1.xml"] = f"""<?xml version="1.0" encoding="UTF-8"?>
<Signature xmlns="urn:weif:10003-1:signature" Id="sig1">
  <SignedInfo><CanonicalizationMethod Algorithm="urn:weif:10003-1:manifest-json-sorted"/>
  <SignatureMethod Algorithm="Ed25519"/>
  <Reference URI="META-INF/manifest.json"><DigestMethod Algorithm="SHA-256"/>
  <DigestValue>{digest.hex()}</DigestValue></Reference></SignedInfo>
  <SignatureValue>{base64.b64encode(sig).decode()}</SignatureValue>
  <KeyInfo><PublicKeyPEM>{pub.decode().strip()}</PublicKeyPEM></KeyInfo>
  <!-- production: X.509 chain + RFC3161 timestamp token slot -->
  <TimestampToken status="absent-prototype"/>
</Signature>
""".encode()

def build():
    base, _ = read_parts(ROOT / "samples/fusion.uotx")
    doc_hash_before = hashlib.sha256(base["uotx/document.fb"]).hexdigest()
    key = ROOT / "samples/repair-demo-key.pem"
    if not key.exists():
        openssl("genpkey", "-algorithm", "ED25519", "-out", str(key))
        print("demo key generated (sample only, never production):", key.name)
    for profile, name in [("A", "repaired-archive.uotx"), ("S", "repaired-sealed.uotx")]:
        parts = dict(base)
        add_repair_parts(parts, profile)
        sign_package(parts, key)
        write_parts(ROOT / "samples" / name, parts)
        assert hashlib.sha256(parts["uotx/document.fb"]).hexdigest() == doc_hash_before
        print(f"built samples/{name} profile={profile} parts={len(parts)} document.fb unchanged")
    return 0

# ---------- verify ----------
def verify(path, passphrase=DEMO_PASS, quiet=False):
    parts, z = read_parts(path)
    checks = []
    def ck(name, ok, detail=""):
        checks.append((name, bool(ok), detail))
    names = z.namelist()
    ck("mimetype first+stored", names[0] == "mimetype" and z.getinfo("mimetype").compress_type == zipfile.ZIP_STORED)
    man = json.loads(parts["META-INF/manifest.json"])
    profile = man.get("profile", "?")
    bad = [n for n, m in man["parts"].items()
           if n not in parts or hashlib.sha256(parts[n]).hexdigest() != m["sha256"]]
    ck("manifest fixity sha256 (all parts)", not bad, ",".join(bad))
    rels = ET.fromstring(parts["_rels/.rels"])
    targets = [r.get("Target") for r in rels]
    ck("rels targets exist", all(t in parts for t in targets),
       ",".join(t for t in targets if t not in parts))
    # forms
    forms = ET.fromstring(parts["uotx/forms.xml"])
    fields = forms.findall("{*}field")
    ids = set(box_ids(parts["uotx/document.fb"]))
    ck("forms declarative, fields bind to real boxes",
       len(fields) == 6 and all(int(f.get("box")) in ids for f in fields),
       f"fields={len(fields)} boxes={sorted(ids)[:6]}...")
    ck("no script/macro parts", not any(n.endswith((".js", ".vbs", ".bas")) for n in parts))
    if profile == "S":
        vals = json.loads(unseal(parts["uotx/form-values.json.seal"], passphrase))
        ck("sealed form-values decrypt (demo passphrase)", set(vals) == set(VALUES))
    else:
        vals = json.loads(parts["uotx/form-values.json"])
        ck("form-values separate from layout", set(vals) == set(VALUES))
    # media
    media = ET.fromstring(parts["uotx/media.xml"])
    item = media.find("{*}item")
    ck("media whitelist+poster+captions+no-autoplay",
       item.get("codec") in ("pcm_s16le", "opus", "av1", "vp9")
       and item.get("part") in parts and item.get("poster") in parts
       and item.get("captions") in parts and item.get("autoplay") == "false"
       and item.get("network") == "forbidden")
    # signature
    import base64
    sig_root = ET.fromstring(parts["_xmlsignatures/sig1.xml"])
    digest_hex = sig_root.find(".//{*}DigestValue").text.strip()
    digest = hashlib.sha256(parts["META-INF/manifest.json"]).digest()
    ck("signature digest matches manifest", digest.hex() == digest_hex,
       "" if digest.hex() == digest_hex else "stale (filled/edited after signing; re-sign)")
    sig = base64.b64decode(sig_root.find(".//{*}SignatureValue").text.strip())
    pub = sig_root.find(".//{*}PublicKeyPEM").text.strip().encode() + b"\n"
    ck("Ed25519 signature verifies", verify_sig(bytes.fromhex(digest_hex), sig, pub))
    # archive rules
    if profile == "A":
        ck("archive A: font+icc+metadata+fallback embedded",
           any(n.startswith("fonts/") and n.endswith(".ttf") for n in parts)
           and "color/sRGB.icc" in parts and "metadata/core.xml" in parts
           and "fallback/page.svg" in parts)
        ck("archive A: no sealed/encrypted parts", not any(n.endswith(".seal") for n in parts))
        ext = [n for n in parts if b"http://" in parts[n] and n.endswith(".xml")
               and b"schemas.openxmlformats" not in parts[n] and b"w3.org" not in parts[n]]
        ck("archive A: no external references", not ext, ",".join(ext))
    ck("permissions declarative present", "uotx/permissions.xml" in parts)
    if not quiet:
        print(f"{path} profile={profile} parts={len(parts)}")
        for name, ok, detail in checks:
            print(f"  {'PASS' if ok else 'FAIL'} {name}" + (f" [{detail}]" if detail and not ok else ""))
    return all(ok for _, ok, _ in checks), checks

def fill(inp, out, pairs):
    parts, _ = read_parts(inp)
    doc_before = hashlib.sha256(parts["uotx/document.fb"]).hexdigest()
    vals = json.loads(parts["uotx/form-values.json"])
    for p in pairs:
        k, v = p.split("=", 1)
        vals[k] = True if v == "true" else (float(v) if v.replace(".", "", 1).isdigit() else v)
    # declarative validation from forms.xml
    forms = ET.fromstring(parts["uotx/forms.xml"])
    for f in forms.findall("{*}field"):
        v = vals.get(f.get("name"))
        if f.get("required") == "true" and v in ("", None, False):
            raise SystemExit(f"validation: {f.get('name')} required")
        if f.get("type") == "number" and v is not None and not (float(f.get("min", "-inf")) <= v <= float(f.get("max", "inf"))):
            raise SystemExit(f"validation: {f.get('name')} out of range")
    parts["uotx/form-values.json"] = json.dumps(vals, indent=1).encode()
    refresh_manifest(parts, "A")
    write_parts(out, parts)
    assert hashlib.sha256(parts["uotx/document.fb"]).hexdigest() == doc_before
    print(f"filled -> {out}; document.fb unchanged; signature now stale by design (re-sign to countersign)")

def selftest():
    ok = True
    for name in ("repaired-archive.uotx", "repaired-sealed.uotx"):
        good, _ = verify(ROOT / "samples" / name)
        print(name, "VERIFY", "PASS" if good else "FAIL"); ok &= good
    with tempfile.TemporaryDirectory() as td:
        filled = Path(td) / "filled.uotx"
        fill(ROOT / "samples/repaired-archive.uotx", filled,
             ["applicant=Pan", "amount=42", "agree=true"])
        good, checks = verify(filled, quiet=True)
        stale = [c for c in checks if c[0].startswith("signature digest")][0]
        print("fill: layout untouched, signature stale detected:", not stale[1]); ok &= not stale[1]
        # tamper: flip a media byte, fixity must catch it
        parts, _ = read_parts(ROOT / "samples/repaired-archive.uotx")
        parts["media/intro.wav"] = parts["media/intro.wav"][:-1] + b"\x00"
        tampered = Path(td) / "tampered.uotx"; write_parts(tampered, parts)
        good, checks = verify(tampered, quiet=True)
        fix = [c for c in checks if c[0].startswith("manifest fixity")][0]
        print("tamper: fixity catches flipped media byte:", not fix[1]); ok &= not fix[1]
        # wrong passphrase must fail
        parts, _ = read_parts(ROOT / "samples/repaired-sealed.uotx")
        try:
            unseal(parts["uotx/form-values.json.seal"], "wrong"); print("seal wrong-pass: FAIL"); ok = False
        except AssertionError:
            print("seal wrong-pass: rejected PASS")
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "build": sys.exit(build())
    elif cmd == "verify":
        good, _ = verify(sys.argv[2]); sys.exit(0 if good else 1)
    elif cmd == "fill": fill(sys.argv[2], sys.argv[3], sys.argv[4:])
    elif cmd == "selftest": sys.exit(selftest())
    else: print(__doc__); sys.exit(2)
