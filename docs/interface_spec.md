# Virtual Sensor Interface Specification
## SWYNEX Embedded Systems Internship — Task 01: Define Interfaces

### 1. Purpose
Define the software-facing interface for the fictional sensor-monitoring practice dataset. This is a simulated interface specification, not a connection to physical sensors or a real client system.

### 2. Input record schema
The interface accepts one record per sensor sample. The original six field names are preserved.

| Field | Type | Required | Description / validation |
|---|---|---:|---|
| `sample_id` | String | Yes | Synthetic sample identifier; preserve as text. |
| `timestamp` | String (ISO 8601) | Yes | Date/time including timezone information; input examples use UTC `Z`. |
| `sensor` | String / enum | Yes | Supported values: `voltage`, `current`, `temperature`. |
| `value` | Number | Yes | Numeric sensor reading; must be finite and non-negative under this project's documented assumption. |
| `threshold` | Number | Yes | Numeric threshold in the same unit as the corresponding sensor value; must be finite and non-negative under this project's documented assumption. |
| `status` | String / enum | Yes | Supported values in supplied data: `open`, `pending`, `closed`. |

### 3. Virtual sensor interfaces and units
| Sensor identifier | Measurement | Proposed unit | Value type |
|---|---|---|---|
| `voltage` | Voltage | volt (`V`) | Numeric |
| `current` | Electric current | ampere (`A`) | Numeric |
| `temperature` | Temperature | degree Celsius (`°C`) | Numeric |

**Unit caveat:** The supplied `data-dictionary.csv` labels `value` and `threshold` as fictional practice values and does not define physical units. The units above are proposed conventions for this interface only. Confirm them with the task owner before treating them as real-world measurement units. `threshold` uses the same unit as `value` for each sensor.

### 4. Interface behavior
- Input format: CSV for the supplied dataset; JSON records are also demonstrated by `mock-input.json`.
- One row/object represents one sample.
- The interface preserves all six source fields and their original meanings.
- The processed CSV adds a `unit` metadata column; it does not overwrite or silently convert source values.
- Missing values are rejected during validation rather than filled with invented values.
- The interface does not reinterpret `status` based on the threshold. Threshold alert semantics are not specified in the supplied files.

### 5. Validation rules and assumptions
1. All six fields must be present.
2. `sample_id` and `sensor` must be non-empty strings.
3. `timestamp` must parse as an ISO 8601 date/time and include timezone information.
4. `sensor` must be one of the three sensor identifiers listed above.
5. `value` and `threshold` must be numeric, finite and non-negative.
6. `status` must be `open`, `pending` or `closed`.
7. No sensor-specific upper/lower operating ranges are asserted because none are supplied in the data dictionary.

### 6. Limitations
- All supplied records are fictional practice data.
- Physical units are proposed, not confirmed by the source.
- No hardware protocol, pinout, sampling rate, communication bus, calibration method, accuracy, or sensor model is specified.
- The meaning of `status` and the exact threshold-trigger behavior are not defined by the source materials.
- This specification validates data shape and basic constraints; it does not establish physical sensor safety or accuracy.
