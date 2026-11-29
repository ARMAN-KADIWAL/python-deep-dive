# Python Deep Dive

A portfolio of 95 Python labs from Al Nafi International College. The projects start with a calculator and an employee CSV file, then build up to a multi-client TCP server, a sales dashboard and a Flask app where each user manages their own tasks.

**[Browse the 95 labs](catalog/README.md)** · **[Run the task manager](Lab%20100/README.md#run-locally)** · **[See test results](docs/VERIFICATION.md)**

## Featured projects

| Project | What to look for | Code and evidence |
| --- | --- | --- |
| [Task manager · Lab 100](Lab%20100/README.md) | A user creates a task, changes its status and deletes it. A second account has its own task list. | [Flask routes](Lab%20100/src/app.py) · [Ownership tests](Lab%20100/tests/test_task_lifecycle.py) |
| [Multi-client TCP server · Lab 82](Lab%2082/README.md) | Several clients share a server. Each message has a length prefix so the receiver can tell where it ends. | [Message framing](Lab%2082/network_core.py) · [Test log](Lab%2082/verification/unittest.log) |
| [Sales dashboard · Lab 63](Lab%2063/README.md) | Twelve months of simulated sales become four views of product trends, annual totals, marketing spend and correlations. | [Plotting code](Lab%2063/lab_63.py) · [Dashboard PDF](Lab%2063/proof/sales_dashboard.pdf) |
| [Inventory management · Lab 94](Lab%2094/README.md) | A stock change triggers notifications. Switching the pricing strategy changes how the same product is priced. | [Inventory model](Lab%2094/src/inventory_system/models/inventory.py) · [Pricing and stock tests](Lab%2094/tests/test_inventory.py) |
| [Typed sales processor · Lab 99](Lab%2099/README.md) | Product rows from a CSV become a revenue report. The model uses `Decimal` for money. | [Sample input](Lab%2099/data/sales_data.csv) · [Processor](Lab%2099/src/data_processor.py) · [Tests](Lab%2099/tests/test_data_processor.py) |

[![Task manager dashboard showing three sample tasks with different priorities and statuses](Lab%20100/docs/task-dashboard.png)](Lab%20100/README.md)

*The task manager running locally with sample tasks. [Open the capstone guide](Lab%20100/README.md).*

<a name="learning-roadmap"></a>
<a name="repository-structure"></a>

## Complete lab index

| Start with | Topics |
| --- | --- |
| Language and object design | [Fundamentals](catalog/fundamentals.md) · [Modules and packages](catalog/packages.md) · [Object-oriented Python](catalog/object-oriented-python.md) |
| Files, data and web apps | [Protocols and files](catalog/protocols-and-files.md) · [Databases and data analysis](catalog/databases-and-analysis.md) · [Flask](catalog/flask.md) |
| Tests and systems | [Testing and debugging](catalog/testing.md) · [Concurrency and sockets](catalog/concurrency-and-sockets.md) · [HTTP, logging and CLI](catalog/http-and-cli.md) |
| Software design | [Patterns and refactoring](catalog/patterns-and-refactoring.md) · [Modern Python and typing](catalog/modern-python.md) · [Full-stack capstone](Lab%20100/README.md) |

<a name="additional-foundational-exercise"></a>

The numbering includes the separately supplied [Lab 2 on type conversion](Lab%202/README.md) and Labs 6–100, with 30 omitted from the supplied sequence. [Find a lab by number](catalog/README.md).

## Getting started

Try the REST API with Python 3.12 and Git. The test uses only the standard library, starts a server on an available loopback port and shuts it down when it finishes.

```bash
git clone https://github.com/ARMAN-KADIWAL/python-deep-dive.git
cd "python-deep-dive/Lab 84"
python3 test_restful_api.py
```

Expect `Ran 1 test` and `OK`. The test creates two users, updates one, deletes it and checks that looking it up returns HTTP 404. [Read the test](Lab%2084/test_restful_api.py).

<a name="scope-and-limitations"></a>
<a name="selected-evidence"></a>

## Verification and evidence

The [verification record](docs/VERIFICATION.md) includes commands, test counts and the source commit for each group of checks. For the visual work, the [Lab 63 gallery](Lab%2063/proof/README.md) includes the charts, a PDF and the underlying correlation table.
