import xml.etree.ElementTree as ET
import os


def summarize_test_report(report_path):
    tree = ET.parse(report_path)
    root = tree.getroot()
    testsuite = root.find('testsuite')
    testcases = testsuite.findall('testcase')

    name = testsuite.attrib['name']
    total_errors = int(testsuite.attrib['errors'])
    total_failures = int(testsuite.attrib['failures'])
    total_skipped = int(testsuite.attrib['skipped'])
    total_tests = int(testsuite.attrib['tests'])
    total_time = float(testsuite.attrib['time'])
    total_timestamp = testsuite.attrib['timestamp']

    tests = []

    for test in testcases:
        test_name = test.attrib['name']
        test_time = float(test.attrib['time'])
        test_classname = test.attrib['classname']
        test_result = 'passed'
        if test.find('failure') is not None:
            test_result = 'failed'
        elif test.find('skipped') is not None:
            test_result = 'skipped'

        tests.append({
            'name': test_name,
            'time': test_time,
            'classname': test_classname,
            'result': test_result
        })

    summary = {
        'name': name,
        'total_errors': total_errors,
        'total_failures': total_failures,
        'total_skipped': total_skipped,
        'total_tests': total_tests,
        'total_time': total_time,
        'total_timestamp': total_timestamp,
        'tests': tests
    }

    return summary


def format_markdown(summary):
    mark = []
    passed = summary['total_tests'] - summary['total_failures'] - summary['total_skipped'] - summary['total_errors']
    mark.append("## Test Report")
    mark.append("")
    mark.append(f"{passed} passed, {summary['total_failures']} failed, {summary['total_skipped']} skipped — {summary['total_time']}s")
    
    mark.append("")
    mark.append("| Test | Result | Time (s) |")
    mark.append("| ---- | ------ | -------- |")

    for test in summary['tests']:
        mark.append(f"| {test['name']} | {test['result']} | {test['time']} |")

    return "\n".join(mark)


result = summarize_test_report('report.xml')

md = format_markdown(result)

summary_path = os.environ.get('GITHUB_STEP_SUMMARY')


if summary_path:
    with open(summary_path, 'a') as f:
        f.write(md + "\n")
else:
    print(md)
