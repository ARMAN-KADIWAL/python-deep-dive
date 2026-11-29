# Concurrency and sockets

[Lab catalog](README.md) · Labs 75–82

Threads coordinate through shared memory, processes exchange data and coroutines yield control while waiting. The socket labs put those choices to work in a server that handles several clients.

| Lab guide | Open first |
| --- | --- |
| [75 · Threads and shared state](../Lab%2075/README.md) | [Compare sequential and concurrent work](../Lab%2075/sequential_vs_concurrent.py) |
| [76 · Thread synchronization](../Lab%2076/README.md) | [Follow a producer and consumer](../Lab%2076/producer_consumer.py) |
| [77 · Multiprocessing](../Lab%2077/README.md) | [Distribute work to a process pool](../Lab%2077/process_pool_demo.py) |
| [78 · Asyncio](../Lab%2078/README.md) | [Schedule coroutines with gather](../Lab%2078/gather_demo.py) |
| [79 · Asynchronous web scraper](../Lab%2079/README.md) | [Inspect the scraper’s concurrency limit](../Lab%2079/async_scraper.py) |
| [80 · Socket fundamentals](../Lab%2080/README.md) | [Follow a TCP server](../Lab%2080/tcp_server.py) |
| [81 · Client and server](../Lab%2081/README.md) | [Trace the threaded server](../Lab%2081/server_threaded.py) |
| [82 · Multi-client TCP server](../Lab%2082/README.md) | [Read the shared history and connection handling](../Lab%2082/multi_server.py) |

Follow one message through its [frame encoder and decoder](../Lab%2082/network_core.py), then inspect the [recorded integration test log](../Lab%2082/verification/unittest.log).

Next topic · [HTTP, text processing and command-line tools](http-and-cli.md)
