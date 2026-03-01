from robocorp.tasks import task
from robocorp import browser
from RPA.HTTP import HTTP
from RPA.Excel.Files import Files
from RPA.Tables import Tables
from RPA.PDF import PDF
from RPA.Archive import Archive

@task
def order_robots_from_RobotSpareBin():
    browser.configure(
        slowmo=0,
    )
    open_robot_order_website()
    download_orders_file()
    get_orders()
    close_popup()
    fill_the_form()
    archive_receipts()

def open_robot_order_website():
    browser.goto("https://robotsparebinindustries.com/#/robot-order")

def download_orders_file():
    http = HTTP()
    http.download(url="https://robotsparebinindustries.com/orders.csv", overwrite=True)

def get_orders():
    tables = Tables()
    orders = tables.read_table_from_csv("orders.csv")
    return orders

def close_popup():
    page=browser.page()
    page.click("button:text('Ok')")

def fill_the_form():
    page=browser.page()
    orders = get_orders()
    for row in orders:
        order_number = row['Order number']
        head = row['Head']
        body = row['Body']
        legs = row['Legs']
        address = row['Address']
        browser.page().select_option("#head", head)
        browser.page().click(f"#id-body-{body}")
        browser.page().fill("[placeholder='Enter the part number for the legs']", legs)
        browser.page().fill("#address", address)
        while True:
            browser.page().click("#order")
            if not browser.page().is_visible(".alert-danger"):
                break
        browser.page().pdf(path=f"output/receipt_{order_number}.pdf")    
        browser.page().click("#order-another")
        close_popup()

def archive_receipts():
    archive = Archive()
    archive.archive_folder_with_zip("output", "output/receipts.zip", include="*.pdf")



