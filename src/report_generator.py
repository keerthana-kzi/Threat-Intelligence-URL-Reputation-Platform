def generate_report(report):

    with open("../reports/url_analysis_report.txt", "w") as file:
        file.write(report)

    print("Report Generated Successfully!")