# Working on Data-Warehouse

Use the bundled traffic sample on Linux. With a disposable TRAFFIC_TEST_DATABASE_URL the snapshot test verifies rollback and rerun counts. Run dbt build using the paths in CI.

## Local checks

After the README setup, run from the repository root.

```sh
python3 -m unittest -v
```

The [verification workflow](.github/workflows/warehouse.yml) retains `dbt/traffic_dbt/target/run_results.json` for seven days after a successful run. Report skipped integration checks separately.
