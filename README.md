# Q-DevKit

Open‑source SDK that unifies quantum circuit construction, simulation, and job submission across IBMQ, Azure Quantum, and AWS Braket with a common Pythonic API.

## Overview

Q-DevKit is an open-source Python SDK designed to eliminate vendor lock-in in quantum computing by providing a unified interface for quantum circuit construction, simulation, and job submission across major quantum cloud providers: IBM Quantum (Qiskit), Azure Quantum, and AWS Braket. With Q-DevKit, researchers and developers can write quantum algorithms once and run them on multiple backends with minimal code changes, accelerating experimentation and focusing efforts on scientific discovery rather than SDK plumbing.

## Core Innovation

Q-DevKit's core innovation lies in its portable, high-level abstractions that automate the complexities of quantum hardware interaction:

- **Unified API**: A single, Pythonic interface for creating circuits, applying transformations, and submitting jobs regardless of the underlying provider SDK.
- **Automatic Backend Selection**: Intelligent routing of quantum jobs to the optimal backend based on real-time estimates of cost, latency, and fidelity.
- **Circuit Transforms & Error Mitigation**: Built-in passes for circuit optimization, error mitigation pipelines, and noise-aware compilation that work across all supported backends.
- **Provider Agnosticism**: Seamlessly switch between IBMQ, Azure Quantum, and AWS Braket by changing a single configuration parameter.

This approach allows users to leverage the strengths of each provider (e.g., IBMQ's superconducting qubits, Azure's trapped-ion systems, Braket's analog Hamiltonian simulation) without learning and maintaining multiple SDKs.

## Tech Stack

- **Language**: Python 3.8+
- **Quantum SDK Wrappers**: 
  - Qiskit (IBM Quantum)
  - Cirq (via Braket/local simulation)
  - PennyLane (for hybrid quantum-classical workflows)
  - AWS Braket SDK
  - Azure Quantum SDK
- **Development & Testing**: 
  - JupyterLab for interactive exploration
  - Pytest for unit and integration testing
- **Dashboard & Monitoring**: 
  - FastAPI for a lightweight web dashboard showing job status, costs, and fidelity estimates
  - React/Material-UI for the frontend (planned)
- **Infrastructure**: 
  - Docker for consistent environments
  - GitHub Actions for CI/CD

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Active accounts with at least one of: IBM Quantum, Azure Quantum, AWS Braket
- Provider-specific credentials configured (see provider docs for details)

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/Q-DevKit.git
cd Q-DevKit

# Install via pip (from source)
pip install -e .

# Optional: Install provider extras
pip install -e .[ibm]    # For IBM Quantum
pip install -e .[azure]  # For Azure Quantum
pip install -e .[braket] # For AWS Braket
# Or install all
pip install -e .[all]
```

### Usage Example

```python
from qdevkit import QuantumCircuit, BackendManager
from qdevkit.providers import IBMQProvider, AzureQuantumProvider, BraketProvider

# Create a simple Bell state circuit
circuit = QuantumCircuit(2)
circuit.h(0)
circuit.cnot(0, 1)
circuit.measure_all()

# Initialize backend manager (auto-selects based on cost/latency/fidelity)
backend_mgr = BackendManager()

# Add providers (credentials loaded from environment variables or config files)
backend_mgr.add_provider(IBMQProvider())
backend_mgr.add_provider(AzureQuantumProvider())
backend_mgr.add_provider(BraketProvider())

# Execute the circuit - backend selection happens automatically
result = backend_mgr.execute(circuit, shots=1024)

# Access results
print(result.get_counts())
```

For more detailed examples, see the [examples/](examples/) directory.

## Roadmap

- **v0.1.0 (Q3 2026)**: 
  - Initial release with IBMQ and Braket support
  - Basic circuit construction and job submission
  - Simple cost-based backend selection
- **v0.2.0 (Q4 2026)**:
  - Azure Quantum integration
  - Advanced error mitigation pipelines (zero-noise extrapolation, probabilistic error cancellation)
  - JupyterLab extension for visualizing circuits and results
- **v0.3.0 (Q1 2027)**:
  - FastAPI dashboard for real-time job monitoring and cost tracking
  - Support for dynamic circuit generation (e.g., VQE ansatzes)
  - Expanded transformation passes (gate synthesis, qubit mapping)
- **v0.4.0 (Q2 2027)**:
  - Hybrid quantum-classical workflow integration (PennyLane interoperability)
  - Benchmarking suite for comparing provider performance
  - Community-driven plugin system for custom backends and transforms
- **v0.5.0 (Q3 2027)**:
  - Native support for analog quantum simulation (Braket Aquila, Azure cold atoms)
  - Quantum machine learning modules (QML)
  - Enhanced documentation and tutorials

## Contributing

We welcome contributions from the quantum computing community! Whether you're fixing bugs, adding features, improving documentation, or providing feedback, your help makes Q-DevKit better.

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -e .[dev]

# Run tests
pytest

# Format code
black .
isort .

# Type checking
mypy .
```

Please read our [Contributing Guide](CONTRIBUTING.md) for detailed instructions on our code of conduct, pull request process, and coding standards.

## License

Q-DevKit is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

Q-DevKit builds upon the excellent work of the open-source quantum computing community. We gratefully acknowledge:

- The developers of [Qiskit](https://qiskit.org/) for their pioneering work in open-source quantum software.
- The teams behind [Cirq](https://quantumai.google/cirq), [PennyLane](https://pennylane.ai/qml), [AWS Braket SDK](https://github.com/aws/amazon-braket-sdk-python), and [Azure Quantum SDK](https://github.com/Azure/azure-quantum-python) for providing the foundational libraries we wrap.
- The quantum researchers and developers whose feedback and use cases continue to shape this project.
- Funding and support from [insert any grants/sponsors if applicable].

Special thanks to early contributors and beta testers who helped validate the unified API concept.

Let's make quantum computing accessible to all—one unified API at a time.

## Status (checkup 2026-08-18)
> Revisado na campanha de repo-checkup. Relatorio completo: `~/repo-checkup/reports/Q-DevKit.md` (local do mantenedor, nao no repo).
- **Build/Install**: scaffold/referencia sem build
- **Smoke test**: N/A
- **Para rodar de ponta-a-ponta precisa de**: nenhum servico externo
- **Inconsistencias conhecidas (README vs codigo)**: nenhuma
- **Seguranca**: sem vulns altas remediadas automaticamente
- **Estado resumido**: scaffold/referencia sem app para rodar
