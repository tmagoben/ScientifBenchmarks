from scientific_benchmarks import run_all
def test_all_reference_benchmarks_pass(): assert all(x['pass'] for x in run_all())
