# Book Zone

Book Zone is a static e-library storefront built with HTML and CSS. It provides a home page, an About page, a visual catalog grouped into Adventure, Thriller, Romantic, and Comedy sections, and login and registration screens.

## Features

- Browse featured books and book categories.
- Navigate between the home, catalog, About, login, and registration pages.
- View a contact form on the home page.
- Use the responsive stylesheets included in `css/`.

## Run locally

No build step or package installation is required. From the repository root, start a local web server:

```sh
python3 -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000) in a browser. You can also open `index.html` directly, though some browser features work better over HTTP.

## Tests

The test suite uses only Python's standard library. It checks that local page, image, stylesheet, and in-page anchor references used by the HTML files resolve:

```sh
python3 -m unittest discover -s tests -v
```

## Project structure

```text
.
├── index.html       # Home page and contact form
├── products.html    # Book catalog
├── About.html       # About page
├── login.html       # Login screen
├── Register.html    # Registration screen
├── css/             # Page stylesheets
├── images/          # Book and brand images
└── tests/           # Static-site reference checks
```

## Current limitations

This repository is a front-end demonstration, not a complete online library or bookstore. The login and registration screens do not authenticate users or save accounts, and the contact form does not submit messages to a service. Book cards are presentation-only and do not implement purchasing, search, or persistent catalog data. External Font Awesome, Google Fonts, and background-image resources require an internet connection.

## License

This project is available under the [MIT License](LICENSE).
