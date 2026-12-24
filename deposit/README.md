# Zenodo DOI deposit

The repository release is `v1.0.0`. Zenodo deposition is prepared but has not
been published because no Zenodo access token is configured on the authoring
machine.

To publish once a token is available:

```powershell
$env:ZENODO_TOKEN = 'replace-with-token'
python deposit/publish_zenodo.py --publish
```

The script creates a deposition, applies the metadata in `zenodo.json`, uploads
one ZIP of the complete versioned artifact and publishes it. It prints the
issued DOI and Zenodo record URL. The token is read only from the environment.

After DOI issuance, add it to `CITATION.cff`, this repository README and the
manuscript Data and Code Availability statement, then replace the GitHub
release attachments with the DOI-bearing final files.
