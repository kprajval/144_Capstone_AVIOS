<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>AVIOS – AI-Driven Virtual Intelligent Operating System</title>
</head>
<body>

<h1>AI-Driven Virtual Intelligent Operating System (AVIOS)</h1>
<h2>Capstone Project – Full Documentation</h2>

<hr>

<h2>Overview</h2>
<p>
AVIOS (AI-Driven Virtual Intelligent Operating System) is an experimental operating-system 
simulation designed to integrate artificial intelligence into core OS scheduling and 
resource-management functions. The project focuses on predicting CPU requirements, optimizing 
task execution order, minimizing waiting time, and improving responsiveness using 
machine-learning-based decision logic.
</p>

<p>This repository contains the build files, testing scripts, and core logic required to simulate the hybrid AI-based CPU scheduling environment.</p>

<hr>

<h2>Motivation</h2>
<p>
Traditional OS schedulers rely on fixed heuristics that cannot dynamically adapt to changing 
workloads. As systems handle increasingly complex tasks, static scheduling often results in 
inefficient CPU usage, high waiting time, and suboptimal throughput.
</p>

<p>AVIOS addresses these limitations by introducing:</p>

<ul>
    <li>Predictive scheduling using machine learning</li>
    <li>Intelligent time-slice estimation</li>
    <li>Hybrid scheduling combining Round Robin, Priority Scheduling, and AI-based predictions</li>
    <li>System performance monitoring and analytics</li>
</ul>

<p>
The objective is to demonstrate how AI-driven logic can significantly enhance scheduling 
efficiency and responsiveness.
</p>

<hr>

<h2>Repository Structure</h2>

<table border="1" cellspacing="0" cellpadding="6">
    <tr>
        <th>Folder / File</th>
        <th>Description</th>
    </tr>
    <tr>
        <td>build/</td>
        <td>Contains setup scripts, configuration files, and initialization components required to run the AVIOS simulation.</td>
    </tr>
    <tr>
        <td>testing/</td>
        <td>Includes test cases, simulated process datasets, validation tools, and benchmarking scripts.</td>
    </tr>
    <tr>
        <td>cmd.txt</td>
        <td>Contains execution commands for building, configuring, and running the AVIOS environment.</td>
    </tr>
</table>

<hr>

<h2>Requirements / Prerequisites</h2>

<h3>Software Requirements</h3>
<ul>
    <li>Python 3.9 or above</li>
    <li>Required Python libraries:
        <ul>
            <li>NumPy</li>
            <li>Pandas</li>
            <li>Scikit-learn</li>
            <li>Matplotlib</li>
        </ul>
    </li>
    <li>Linux-based OS recommended for simulation</li>
</ul>

<h3>Hardware Requirements</h3>
<ul>
    <li>Minimum 4 GB RAM</li>
    <li>Multi-core CPU recommended for scheduling simulation</li>
</ul>

<p>Tests verified on Kali Linux and VMware-based virtual machines.</p>

<hr>

<h2>Installation / Build Instructions</h2>

<ol>
    <li>Clone the repository using Git.</li>
    <li>Navigate to the <strong>build</strong> directory. It contains main setup and environment initialization files.</li>
    <li>Open <strong>cmd.txt</strong> to view:
        <ul>
            <li>Scheduler initialization commands</li>
            <li>Process simulation commands</li>
            <li>Monitoring / analytics instructions</li>
        </ul>
    </li>
    <li>Configure environment variables if required (debug mode, prediction module toggle, scheduling type).</li>
    <li>Execute the build instructions provided in the build folder.</li>
</ol>

<hr>

<h2>Usage / Running the Project</h2>

<p>After completing setup, run the main scheduler script from the build environment.</p>

<p>Select an input process list or use auto-generated workloads.</p>

<h3>Available Scheduling Modes</h3>
<ul>
    <li>Round Robin</li>
    <li>Priority Scheduling</li>
    <li>Hybrid AI-Based Scheduler</li>
</ul>

<p>The system generates:</p>
<ul>
    <li>Gantt charts (optional)</li>
    <li>CPU utilization logs</li>
    <li>Waiting and turnaround time statistics</li>
    <li>Prediction accuracy metrics</li>
    <li>Execution trace logs</li>
</ul>

<hr>

<h2>Testing</h2>

<p>The <strong>testing</strong> folder includes:</p>

<ul>
    <li>Pre-defined process datasets</li>
    <li>Automated validation and comparison scripts</li>
    <li>Tools to measure:
        <ul>
            <li>Execution time</li>
            <li>Average waiting time</li>
            <li>Average turnaround time</li>
            <li>Context-switch overhead</li>
        </ul>
    </li>
    <li>Logs for performance comparison with and without AI predictions</li>
</ul>

<p>Run tests by executing scripts inside the testing directory. Each script contains inline documentation.</p>

<hr>

<h2>Known Issues / Limitations</h2>

<ul>
    <li>Simulation runs in user space; kernel-level behavior cannot be fully replicated.</li>
    <li>Prediction accuracy varies with different workload patterns.</li>
    <li>Real-time OS factors (interrupt handling, low-level preemption) are not fully emulated.</li>
    <li>Machine learning components may require multiple training iterations for stable outputs.</li>
</ul>

<hr>

<h2>End of Documentation</h2>

</body>
</html>
