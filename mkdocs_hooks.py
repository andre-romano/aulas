
""" MkDocs hooks for processing GitHub Flavored Markdown (GFM) and normalizing links. """

import os
import re
import unicodedata

LINK_RE = re.compile(r"(\[[^\]]*\]\()([^)#\s]+)(#[^)\s]+)?(\))")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
LIST_ITEM_RE = re.compile(r"^(\s*)((?:[-*+]|\d+[.)])\s+\S.*)$")
HEADING_RE = re.compile(r"^\s*#{1,6}\s+\S")
HR_RE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")

# Mapeamento: "ALERTA_GITHUB": ("tipo_admonition_mkdocs", "Título em Português")
ALERT_MAP = {
    "NOTE": ("note", "Nota"),
    "TIP": ("tip", "Dica"),
    "IMPORTANT": ("info", "Importante"),
    "WARNING": ("warning", "Atenção"),
    "CAUTION": ("danger", "Cuidado"),
}
ALERT_HEADER_RE = re.compile(
    r"^(\s*)>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$",
    re.IGNORECASE,
)
BLOCKQUOTE_LINE_RE = re.compile(r"^(\s*)>(?:\s?(.*))?$")


def github_slugify(value, separator="-"):
    """
    Slugify a string to be URL-friendly, following GitHub's slugification rules.
    This function normalizes the input string to Unicode NFC form, converts it to lowercase,
    removes any non-word characters (excluding whitespace and hyphens), and replaces spaces with the specified separator.

    :param value: str: The input string to be slugified.
    :param separator: str: The separator to use for replacing spaces.
    :return: str: The slugified string.
    """
    text = unicodedata.normalize("NFC", value).lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return text.replace(" ", separator)


def on_config(config):
    """
    Hook to modify the MkDocs configuration before the build process.
    This function sets the slugify function for the table of contents (TOC) to use
    the GitHub-style slugification, ensuring that headings in the documentation are
    converted to URL-friendly slugs in a manner consistent with GitHub's behavior.

    :param config: dict: The MkDocs configuration dictionary.
    :return: dict: The modified MkDocs configuration dictionary with the GitHub slugify function set for the TOC.
    """
    config.mdx_configs.setdefault("toc", {})["slugify"] = github_slugify
    return config


def convert_github_alerts(markdown):
    lines = markdown.splitlines()
    out = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    i = 0

    while i < len(lines):
        line = lines[i]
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
            i += 1
            continue

        if not in_fence:
            header_match = ALERT_HEADER_RE.match(line)
            if header_match:
                base_indent = header_match.group(1)
                alert_key = header_match.group(2).upper()
                inline_title = header_match.group(3).strip()

                admon_type, default_title = ALERT_MAP[alert_key]
                title = (inline_title or default_title).replace('"', '\\"')

                # Garante linha em branco antes do admonition (exigência do Python-Markdown)
                if out and out[-1].strip() != "":
                    out.append("")

                admon_header = f'{base_indent}!!! {admon_type} "{title}"'
                out.append(admon_header)
                i += 1

                bq_indent_stack = []

                while i < len(lines):
                    next_line = lines[i]
                    # Se iniciar um novo alerta imediatamente abaixo, encerra o atual
                    if ALERT_HEADER_RE.match(next_line):
                        break

                    bq_match = BLOCKQUOTE_LINE_RE.match(next_line)
                    if not bq_match:
                        break

                    content = bq_match.group(2) or ""
                    if content.strip() == "":
                        out.append("")
                        bq_indent_stack = []
                    else:
                        is_hr = bool(HR_RE.match(content))
                        list_match = None if is_hr else LIST_ITEM_RE.match(content)

                        if list_match:
                            sub_raw_indent = len(content) - len(content.lstrip(" "))
                            sub_body = list_match.group(2)

                            if not bq_indent_stack:
                                bq_indent_stack = [sub_raw_indent]
                            elif sub_raw_indent > bq_indent_stack[-1]:
                                bq_indent_stack.append(sub_raw_indent)
                            elif sub_raw_indent < bq_indent_stack[-1]:
                                while len(bq_indent_stack) > 1 and bq_indent_stack[-1] > sub_raw_indent:
                                    bq_indent_stack.pop()
                                if bq_indent_stack[-1] != sub_raw_indent:
                                    bq_indent_stack[-1] = sub_raw_indent

                            sub_norm_indent = (len(bq_indent_stack) - 1) * 4

                            # Insere linha em branco se a lista começar colada a um parágrafo dentro do alerta
                            prev_line = out[-1]
                            if (
                                prev_line.strip() != ""
                                and prev_line != admon_header
                                and not LIST_ITEM_RE.match(prev_line.strip())
                            ):
                                out.append("")

                            out.append(f"{base_indent}    {' ' * sub_norm_indent}{sub_body}")
                        else:
                            bq_indent_stack = []
                            out.append(f"{base_indent}    {content}")

                    i += 1

                # Garante linha em branco após o bloco do admonition
                if i < len(lines) and lines[i].strip() != "":
                    out.append("")
                continue

        out.append(line)
        i += 1

    return "\n".join(out)


def normalize_gfm_blocks(markdown):
    """ 
    Normalize GitHub Flavored Markdown blocks to ensure consistent indentation and spacing.
    This function processes the input markdown string and normalizes the indentation of list items,
    headings, and other elements, so that MkDocs interprets them correctly (4-space indent).

    :param markdown: str: The input markdown string to be normalized.
    :return: str: The normalized markdown string.
    """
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
    """
    Hook to process the markdown content of a page before it is rendered.
    This function normalizes GitHub Flavored Markdown blocks and rewrites relative links to ensure
    they point to the correct files after the build process. It handles links to directories by
    rewriting them to point to the README.md or index.md file within that directory.

    :param markdown: str: The markdown content of the page.
    :param page: Page: The MkDocs page object.
    :param config: dict: The MkDocs configuration dictionary.
    :param files: Files: The MkDocs files object.
    :return: str: The processed markdown content.
    """
    markdown = convert_github_alerts(markdown)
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
