
"""Практична робота 5. Задача 2. Навігація."""


def build_nav(site: dict) -> str:
    """Повертає HTML-фрагмент меню навігації."""

    sections = site.get("sections", [])

    items = []

    for section in sections:
        items.append(
            f'<li><a href="#{section["id"]}">{section["title"]}</a></li>'
        )

    items.append('<li><a href="#contact">Зв\'язок</a></li>')

    return (
        '<nav id="site-nav">\n'
        '  <ul>\n'
        + '\n'.join('    ' + item for item in items)
        + '\n  </ul>\n'
        '</nav>'
    )
