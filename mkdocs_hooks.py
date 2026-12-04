import os
import re
import unicodedata

LINK_RE = re.compile(r"(\[[^\]]*\]\()([^)#\s]+)(#[^)\s]+)?(\))")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
LIST_ITEM_RE = re.compile(r"^(\s*)((?:[-*+]|\d+[.)])\s+\S.*)$")
HEADING_RE = re.compile(r"^\s*#{1,6}\s+\S")
HR_RE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")


def github_slugify(value, separator="-"):
    text = unicodedata.normalize("NFC", value).lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return text.replace(" ", separator)


def on_config(config):
    config.mdx_configs.setdefault("toc", {})["slugify"] = github_slugify
    return config


def normalize_gfm_blocks(markdown):
    lines = markdown.splitlines()
    out = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    indent_stack = []
    last_raw_indent = 0
    last_norm_indent = 0

    for line in lines:
        raw_indent = len(line) - len(line.lstrip(" "))
        fence_match = FENCE_RE.match(line)

        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False

            if indent_stack and raw_indent > 0:
                delta = max(0, last_norm_indent - last_raw_indent)
                out.append((" " * delta) + line)
            else:
                out.append(line)
            continue

        if in_fence:
            if indent_stack and raw_indent > 0:
                delta = max(0, last_norm_indent - last_raw_indent)
                out.append((" " * delta) + line)
            else:
                out.append(line)
            continue

        if line.strip() == "":
            out.append(line)
            continue

        is_hr = bool(HR_RE.match(line))
        list_match = None if is_hr else LIST_ITEM_RE.match(line)
        is_heading = bool(HEADING_RE.match(line))

        if list_match and (indent_stack or raw_indent < 4):
            item_body = list_match.group(2)

            if not indent_stack:
                indent_stack = [raw_indent]
            elif raw_indent > indent_stack[-1]:
                indent_stack.append(raw_indent)
            elif raw_indent < indent_stack[-1]:
                while len(indent_stack) > 1 and indent_stack[-1] > raw_indent:
                    indent_stack.pop()
                if indent_stack[-1] != raw_indent:
                    indent_stack[-1] = raw_indent

            depth = len(indent_stack) - 1
            norm_indent = depth * 4
            last_raw_indent = raw_indent
            last_norm_indent = norm_indent
            line = (" " * norm_indent) + item_body

            if out:
                prev = out[-1]
                if (
                    prev.strip() != ""
                    and not LIST_ITEM_RE.match(prev)
                    and not prev.lstrip().startswith((">", "#", "|"))
                ):
                    out.append("")

            out.append(line)
            continue

        if indent_stack and raw_indent > 0 and not is_heading:
            delta = max(0, last_norm_indent - last_raw_indent)
            out.append((" " * delta) + line)
            continue

        indent_stack = []

        if is_heading and out:
            prev = out[-1]
            if prev.strip() != "" and not prev.lstrip().startswith((">", "#", "|")):
                out.append("")

        out.append(line)

    return "\n".join(out)


def on_page_markdown(markdown, page, config, files):
    markdown = normalize_gfm_blocks(markdown)
    docs_dir = config["docs_dir"]
    page_dir = os.path.dirname(os.path.join(docs_dir, page.file.src_path))

    def replace_link(match):
        prefix, target, anchor, suffix = match.groups()
        anchor = anchor or ""

        if "://" in target or target.startswith(("mailto:", "/")):
            return match.group(0)

        resolved = os.path.normpath(os.path.join(page_dir, target))

        # Rewrite directory links (e.g., ./banco_dados/ or ./..) to README.md / index.md
        if os.path.isdir(resolved):
            for candidate in ("README.md", "index.md"):
                candidate_path = os.path.join(resolved, candidate)
                if os.path.isfile(candidate_path):
                    rel = os.path.relpath(candidate_path, page_dir).replace(os.sep, "/")
                    return f"{prefix}{rel}{anchor}{suffix}"

        # Rewrite links pointing to root README.md after it is moved to index.md
        if resolved == os.path.join(docs_dir, "README.md") and not os.path.exists(resolved):
            root_index = os.path.join(docs_dir, "index.md")
            if os.path.isfile(root_index):
                rel = os.path.relpath(root_index, page_dir).replace(os.sep, "/")
                return f"{prefix}{rel}{anchor}{suffix}"

        return match.group(0)

    return LINK_RE.sub(replace_link, markdown)
