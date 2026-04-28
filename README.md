# O-RAN E2SM-KPM DoS Detection Dataset

This repository contains UE-level O-RAN E2SM-KPM telemetry collected from a software-based 5G O-RAN testbed for binary DoS attack detection. The dataset was collected using standardized RAN performance measurements only; it does not use packet payloads, packet captures, or protocol-specific packet inspection.

## Dataset Summary

| Property | Value |
|---|---:|
| Total samples | 529,434 |
| Benign samples | 264,717 |
| Attack samples | 264,717 |
| Class balance | 50.00% benign / 50.00% attack |
| Reporting interval | 250 ms |
| Telemetry source | O-RAN E2SM-KPM reports |
| Reporting granularity | Per-UE Style 5 KPM telemetry |
| Modeling KPM features | 8 |
| Task | Binary anomaly detection / DoS detection |
| Labels | Source-based ground truth from benign UE vs attacker UE |

## Repository Layout

```text
.
├── data/
│   ├── download_labeled.csv
│   ├── mobile_stream_bunny_u800dos_labeled.csv
│   ├── mobile_stream_labeled.csv
│   ├── teams01_labeled.csv
│   ├── teams02_labeled.csv
│   ├── twitch_labeled.csv
│   ├── upload_labeled.csv
│   └── youtube_labeled.csv
├── metadata/
│   ├── class_distribution.csv
│   ├── dataset_manifest.csv
│   ├── feature_dictionary.csv
│   ├── label_distribution.csv
│   └── scenario_distribution.csv
├── scripts/
│   └── build_consolidated_dataset.py
├── LICENSE.txt
└── README.md
```

## Dataset Files

| File | Scenario | Samples | Benign | Attack |
|---|---|---:|---:|---:|
| `data/download_labeled.csv` | Download / Slow HTTP DoS | 12,010 | 6,005 | 6,005 |
| `data/mobile_stream_bunny_u800dos_labeled.csv` | Mobile-originated stream with volumetric DoS | 78,950 | 39,475 | 39,475 |
| `data/mobile_stream_labeled.csv` | Mobile-originated stream with volumetric DoS | 79,402 | 39,701 | 39,701 |
| `data/teams01_labeled.csv` | Microsoft Teams / Slow HTTP DoS | 63,690 | 31,845 | 31,845 |
| `data/teams02_labeled.csv` | Microsoft Teams / Slow HTTP DoS | 64,004 | 32,002 | 32,002 |
| `data/twitch_labeled.csv` | Twitch streaming with volumetric DoS | 79,340 | 39,670 | 39,670 |
| `data/upload_labeled.csv` | Bulk upload with volumetric DoS | 72,210 | 36,105 | 36,105 |
| `data/youtube_labeled.csv` | YouTube streaming with volumetric DoS | 79,828 | 39,914 | 39,914 |

## Collection Method

The dataset was collected from a containerized 5G testbed using:

- `srsRAN Project` gNB configured as an O-RAN E2 Node.
- `srsRAN` UEs acting as controlled benign and attacker traffic sources.
- `Open5GS` 5G Core for end-to-end connectivity.
- Near-RT RIC monitoring over the E2 interface.
- An analytics xApp subscribing to E2SM-KPM telemetry and forwarding measurements to persistent storage.

Benign traffic was generated using real application activity, including YouTube, Twitch, Microsoft Teams, bulk upload/download, and UE-originated live streaming. DoS traffic was generated from a separate attacker UE using volumetric flooding attacks and Slow HTTP DoS traffic.

## Labeling

Ground-truth labels are source-based:

- Samples from the benign UE are labeled with `Benign_*`.
- Samples from the attacker UE are labeled with attack-specific labels such as `TCP_SYN_DoS`, `UDP_Flood`, `ICMP_Flood`, or `SlowHTTP_DoS`.

For binary detection, labels beginning with `Benign` should be mapped to `benign`; all other labels should be mapped to `attack`.

## Features

The CSV files include only the 8 KPM features used in the final modeling pipeline, plus `Timestamp`, `UE_id`, `label`, and `scenario`.

| Feature | Description |
|---|---|
| `RRU.PrbTotDl` | Total downlink PRB utilization expressed as a percentage. |
| `RRU.PrbTotUl` | Total uplink PRB utilization expressed as a percentage. |
| `DRB.UEThpDl` | Average UE downlink throughput. |
| `DRB.UEThpUl` | Average UE uplink throughput. |
| `DRB.RlcSduTransmittedVolumeDL` | Downlink RLC SDU transmitted volume during the measurement interval. |
| `DRB.RlcSduTransmittedVolumeUL` | Uplink RLC SDU transmitted volume during the measurement interval. |
| `DRB.RlcSduDelayDl` | Average downlink RLC SDU delay for initial packet transmission. |
| `DRB.RlcDelayUl` | Average uplink RLC packet delay. |

See `metadata/feature_dictionary.csv` for column-level descriptions.

## Distribution Tables

### Class Distribution

| Class | Samples | Percentage |
|---|---:|---:|
| Benign | 264,717 | 50.00% |
| Attack | 264,717 | 50.00% |
| Total | 529,434 | 100.00% |

### Scenario Distribution

| Scenario | Attack samples | Benign samples | Total samples |
|---|---:|---:|---:|
| `download` | 6,005 | 6,005 | 12,010 |
| `modified_mobile_stream_bunny_with_u800dos_ran_metrics` | 39,475 | 39,475 | 78,950 |
| `modified_mobile_stream_ran_metrics` | 39,701 | 39,701 | 79,402 |
| `teams01` | 31,845 | 31,845 | 63,690 |
| `teams02` | 32,002 | 32,002 | 64,004 |
| `twitch` | 39,670 | 39,670 | 79,340 |
| `upload` | 36,105 | 36,105 | 72,210 |
| `youtube` | 39,914 | 39,914 | 79,828 |

### Sublabel Distribution

| Label | Class | Samples |
|---|---|---:|
| `Benign_Stream` | Benign | 79,176 |
| `Benign_Teams` | Benign | 63,847 |
| `Benign_Youtube` | Benign | 39,914 |
| `Benign_Twitch` | Benign | 39,670 |
| `Benign_Upload` | Benign | 36,105 |
| `Benign_Download` | Benign | 6,005 |
| `SlowHTTP_DoS` | Attack | 69,852 |
| `UDP_Flood` | Attack | 22,589 |
| `TCP_Xmas_DoS` | Attack | 22,195 |
| `TCP_URG_DoS` | Attack | 22,191 |
| `TCP_ACK_DoS` | Attack | 22,179 |
| `TCP_FIN_DoS` | Attack | 22,169 |
| `TCP_SYN_DoS` | Attack | 22,154 |
| `TCP_PUSH_DoS` | Attack | 22,144 |
| `TCP_Ymas_DoS` | Attack | 22,054 |
| `ICMP_Flood` | Attack | 17,190 |

## Building a Consolidated CSV

The repository stores the dataset as scenario-level CSV files to keep the source runs transparent. To create one combined CSV:

```bash
python scripts/build_consolidated_dataset.py
```

This writes:

```text
data/oran_dos_kpm_consolidated.csv
```

The script also adds a `binary_class` column derived from the original `label` column.
