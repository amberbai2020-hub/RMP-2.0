# RMP-2.0

1. Set up Github Action to run data_downloader.py every once per 6-months, updating the Rate My Professor CSV data source regularly for accuracy

## Prerequisites

Install python version 3.11 (for example using Anaconda)

## Instructions

1. Clone [the repo](https://github.com/amberbai2020-hub/RMP-2.0) from GitHub

2. Navigate to the local repo from the command line
#Always need to confirm before running the project

```sh
cd ~/Downloads/RMP-2.0
```

3. Create a new Anaconda virtual environment called "rps-env" (first time only):
#Virtual environment created such that we satisfy the dependencies the code requires, such as the version of Python and the necessary third-party packages

```sh

conda create -n rmp-env python=3.11

```

4. Activate the virtual environment (every time you come back to the project):

```sh
conda activate rmp-env
```

5. Install package dependencies

```sh
pip install -r requirements.txt
```
