# DR-MeshLab

**ID:** DR-MeshLab
**Dependency:** MeshLab
**Owner:** Justin Grimes (zelon88)

Under [SOP-008](../../SOP/SOP-008_DEPENDENCY_APPROVAL.md). [The register](README.md) says what each word below means.

## Approval 1

**Use:** Converts 3D models in canon's Model pipeline. It lapses by the Owner's decision, [WO-0007](../../WORK_ORDERS/WO-0007_MODEL_PIPELINE_WITHOUT_MESHLAB.md).
**Approved:** 11/04/2026, by the Owner: audited by the Owner himself, before this repository began
**Expires:** 01/01/2027
**Facts from:** HRProprietary v5.1.5, `5775f81`

| Product | Records | Standing | Facts of its own | How it was judged |
| :--- | :--- | :--- | :--- | :--- |
| HRProprietary | Model | CARRIED | – | – |
| HRCloud3 | Model | NOT RUN | – | – |

```text
  Facts this approval was given for
    Manifest                                      Resources/Contract/depends.php
    Binary                                        meshlabserver
    Programs                                      -
    Install type                                  apt
    Package                                       meshlab
    Minimum version                               2020.09
    License                                       GPL-3.0
    Source                                        https://www.meshlab.net
    Maximum version                               -
    Build                                         -
    Build files                                   -
    Sandbox profile                               meshlab dc4babefb1aadfc5
```

```text
  Approval record
    Status                                        ADOPTED
    Approved on                                   11/04/2026
    Expires on                                    01/01/2027
    Audited by                                    Justin Grimes (@zelon88)
    Audit outcome                                 PASSED WITH CONDITIONS
    Notes or Conditions                           Legacy CLI component. Prone to parsing failures with complex geometry data. Must always run encapsulated inside Bubblewrap.

  Audit answers. Every one is a judgement a person records here.
    1a Security design is amenable to ours        No. MeshLab is primarily developed as an interactive, graphic-heavy desktop application rather than
                                                  a hardened, server-side background processor. It lacks corporate security service level agreements (SLAs),
                                                  has no explicit, centralized vendor vulnerability disclosure framework, and relies entirely on standard GitHub issues
                                                  for security flaw reports. The underlying parsing logic processes highly untrusted, arbitrary 3D coordinate structures.
    1b Recent CVEs, issues or exploits            High Risk. Multi-format 3D geometry parsers are historically prone to memory validation bugs.
                                                  Vulnerabilities like CVE-2023-41221, CVE-2023-41222, and CVE-2023-38933 involve heap-based buffer overflows,
                                                  out-of-bounds reads, and integer anomalies inside its asset-import wrappers (specifically handling U3D, OBJ, and PLY files).
                                                  A malformed 3D model containing impossible polygon coordinates can crash the thread or yield arbitrary code execution.
    1c Development activity & breakage risk       Active Desktop Development / Severe CLI Breakage Risk. While the core MeshLab project is actively maintained
                                                  for desktop environments, the standalone `meshlabserver` CLI binary was officially deprecated and dropped by upstream
                                                  in late 2020 (v2020.06+) in favor of PyMeshLab. Relying on `meshlabserver` introduces high breakage risk on newer host
                                                  operating systems if the distribution drops the legacy package, or if internal automation commands expect deprecated switches.
    1d What it needs to function                  Resource Intensive / Virtual Render Tree. Requires extensive CPU threading and memory allocations to process,
                                                  clean, and repair multi-million polygon triangular meshes. Operates as a stateless execution loop requiring local
                                                  file system read/write capabilities to map input assets. Links heavily against the Assimp asset library and system C++ libraries.
    1e Can it be sandboxed or isolated            Highly Amenable. Mesh manipulation is a self-contained, purely mathematical geometry translation matrix.
                                                  It requires zero network access, zero root administrative capabilities, and zero system IPC bindings.
                                                  It functions seamlessly when completely isolated inside an ephemeral, zero-network Bubblewrap sandbox jail.
    1f Security options & hardened configuration  None native to the utility. Hardening must be applied completely from the outside. The utility must be wrapped
                                                  inside a strict Bubblewrap namespace configuration that drops all Linux capabilities, forces an empty tmpfs layout,
                                                  and mounts only the direct, read-only conversion target directories.
    1g Could another dependency do this better    Yes. Upstream explicitly recommends **PyMeshLab** (the Python-bound filter engine) as a direct replacement
                                                  for the deprecated `meshlabserver` binary. If the platform configuration allows Python bindings, migrating
                                                  to PyMeshLab is highly recommended to align with upstream maintenance tracks.
    1h Origin & supply chain risk                 Low-Medium Risk. Maintained transparently by the Visual Computing Lab of ISTI-CNR.
                                                  Source tracking and issue workflows are managed publicly on GitHub. Because this is an `apt` installation type,
                                                  the primary supply chain vetting burden is delegated to your Linux distribution's package security team.
    1i Dependency traps for existing installs     The Headless Display Initialization Trap. Because MeshLab is fundamentally built on top of the Qt desktop GUI
                                                  framework, executing `meshlabserver` inside a minimalist, headless server or minimal container can trigger immediate
                                                  initialization failures if the tool tries to hook into an absent X11 server windowing system, occasionally requiring
                                                  a virtual frame buffer (`xvfb-run`) to pass stability verification checks.
    2a System package versus a source build       System Package Acceptable ONLY to avoid the extreme complexity of compiling legacy desktop Qt frameworks
                                                  and 3D rendering wrappers from scratch inside a thin server container. The system package handles
                                                  underlying geometry library linkage configurations automatically.
    2b Build flags, libraries & features          Default package compilation flags applied by apt are sufficient when fully encapsulated by Bubblewrap.
    2c Minimum version & version edge cases       2020.09+ as defined by the manifest facts. Note that versions around this specific boundary sit directly
                                                  on the deprecation edge of `meshlabserver`, making close verification of your distribution's explicit binary placement necessary.
    2d Licensing implications of the build        GNU General Public License (GPL-3.0). Standard copyleft framework. Safe for internal conversion loops,
                                                  but requires careful architectural separation if you bundle or redistribute the custom application stack commercially.
    3a Distribution method                        Standard distribution native package manager repositories (apt).
    3b Download source used                       Official distribution mirror networks.
    3c How an installer obtains this version      Automated package fetch via the platform package tool (apt-get install -y meshlab).
    3d Inspection of any bundled binary or code   Inspection Practical but Difficult. Extensive open-source C++ framework with massive mathematical abstractions
                                                  and formatting filters that require specific 3D graphics rendering pipeline expertise to audit effectively.
    3e Sanity check of the build system           Relies entirely on the distribution package builder's native architecture integration tests.
    3f Build script provided                      No.
```

## History

| Approval | Approved on | Expires on | Text | State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 11/04/2026 | 01/01/2027 | `fa3c4c48491b5e53` | CURRENT |
