import os
import re
import unicodedata

LINK_RE = re.compile(r"(\[[^\]]*\]\()([^)#\s]+)(#[^)\s]+)?(\))")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\S")
HR_RE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")


def github_slugify(value, separator="-"):
    text = unicodedata.normalize("NFC", value).lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return text.replace(" ", separator)


def on_config(config):
    config.mdx_configs.setdefault("toc", {})["slugify"] = github_slugify
    return config


def fix_cuddled_lists(markdown):
    lines = markdown.splitlines()
    out = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in lines:
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            out.append(line)
            continue

        if not in_fence and LIST_ITEM_RE.match(line) and not HR_RE.match(line):
            if out:
                prev = out[-1]
                if (
                    prev.strip() != ""
                    and not LIST_ITEM_RE.match(prev)
                    and not prev.lstrip().startswith((">", "#", "|"))
                ):
                    out.append("")

        out.append(line)

    return "\n".join(out)


def on_page_markdown(markdown, page, config, files):
    markdown = fix_cuddled_lists(markdown)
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
