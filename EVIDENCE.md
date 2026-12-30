# Lab 18 execution

UTC 2026-12-30T16:30:01.598563+00:00

## Runtime

~~~text
$ python -V
Python 3.14.11
Exit 0
~~~

## Demo

~~~text
$ python demo.py
SIMULATION ('worker', ['Pending', 'Scheduled', 'Pulling (simulated)', 'Running', 'Ready'])
SIMULATION (None, ['Pending', 'Insufficient cpu'])
Exit 0
~~~

## Acceptance

~~~text
$ python -m unittest -v
test_capacity (test_demo.Acceptance.test_capacity) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
Exit 0
~~~
