"""Render the Jinja2 templates to plain static HTML for deployment (e.g. GitHub Pages).

Run after generate_thumbnails.py, whenever templates or content change:

    python build.py

Writes index.html, photography/index.html and about/index.html into the project
root, right next to the existing static/ folder - no files are copied or duplicated.
"""

import os

from jinja2 import Environment, FileSystemLoader

THUMBNAIL_FOLDER = 'static/thumbnails'
TEMPLATES_FOLDER = 'templates'

PAGES = [
    ('gallery.html', 'index.html'),
    ('gallery.html', 'photography/index.html'),
    ('about.html', 'about/index.html'),
]


def build():
    env = Environment(
        loader=FileSystemLoader(TEMPLATES_FOLDER),
        trim_blocks=True,
        lstrip_blocks=True,
        autoescape=True,
    )

    images = sorted(os.listdir(THUMBNAIL_FOLDER))

    for template_name, output_path in PAGES:
        template = env.get_template(template_name)
        html = template.render(images=images)

        output_dir = os.path.dirname(output_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html)

        print(f"Wrote {output_path}")


if __name__ == '__main__':
    build()
