# Values of the 16 iOS-17-new device-tree properties (from iPad 7 j171ap 17.7)

| property | len | value (iPad 7) | for A11: copy or regenerate? |
|---|---|---|---|
| app-macho-architecture | 6 | `arm64` | COPY (A11 is arm64 too) |
| bcd-usb-version | 4 | 0x00020000 | COPY (device-neutral) |
| e-apfs | 4 | 1 | COPY |
| partition-style | 4 | `iOS` | COPY |
| panic-trace-mode | 4 | 0 | COPY |
| sched-preemption-disable-mode | 4 | 0 | COPY |
| trm-enabled | 4 | 1 | COPY |
| trm-profile | 4 | 3 | COPY (verify vs thermal tuning) |
| interrupt-masked-debug-mode | 4 | 2 | COPY |
| framebuffer-identifier | 2 | `0` | COPY |
| cl4-entropy | 128 | all-zero placeholder | COPY (zeroed) |
| host-os-information | 128 | all-zero placeholder | COPY (zeroed) |
| **device-tree-tag** | 31 | `EmbeddedDeviceTrees-8408.142.2` | **REGENERATE** - must match the iPhone 8's own DT build, not the iPad's |
| **chrome-identifier** | 37 | `com.apple.dt.devicekit.chrome.tablet` | **REGENERATE** - iPad = "tablet"; iPhone 8 needs the phone identifier |
| **interrupt-masked** | 8 | 0x009e292608000000 | **REGENERATE** - SoC/AIC-specific; use the T8015 value, NOT the iPad's T8010 value |
| **interrupt-masked-b** | 8 | 0x009e292608000000 | **REGENERATE** - same, T8015-specific |

Takeaway: 12 of 16 are safe direct copies; 4 are device/SoC/form-factor-specific and copying them
from the iPad would be a bug. The `interrupt-masked*` pair especially must come from T8015, not the
A10 donor. Static analysis; nothing tested.
