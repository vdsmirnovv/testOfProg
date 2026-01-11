from pages.contact_page import ContactPage


def test_valid_contact_form(driver, contact_url):
    page = ContactPage(driver)
    page.open(contact_url)

    page.fill_form("Илья", "test@example.com", "Привет, мир")
    page.submit()

    assert "Форма успешно отправлена!" in page.get_result_message()


def test_invalid_contact_form_empty_name(driver, contact_url):
    page = ContactPage(driver)
    page.open(contact_url)

    page.fill_form("", "test@example.com", "Привет, мир")
    page.submit()

    msg = page.get_result_message()
    assert "Исправьте ошибки!" in msg
    assert "Имя обязательно" in msg


def test_invalid_contact_form_bad_email(driver, contact_url):
    page = ContactPage(driver)
    page.open(contact_url)

    page.fill_form("Илья", "not-an-email", "Привет, мир")
    page.submit()

    msg = page.get_result_message()
    assert "Исправьте ошибки!" in msg
    assert "Некорректный email" in msg
