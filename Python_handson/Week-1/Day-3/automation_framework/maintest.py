import browser
import login
import testdata
import report

browser.launch_browser()
users = testdata.get_test_user()
for user in users:
    login.log(user["username"],user["password"])
report.generate_report()
