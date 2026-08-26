async function loadProjects() {
    try {
        const response = await fetch("http://127.0.0.1:8000/projects/");
        const projects = await response.json();

        const container = document.getElementById("projects-container");

        container.innerHTML = "";

        projects.forEach((project) => {
            container.innerHTML += `
                <div class="project-card">
                    <h3>${project.project_name}</h3>
                    <p>Cloud: ${project.cloud_provider}</p>
                    <p>Status: ${project.status}</p>
                </div>
            `;
        });

    } catch (error) {
        console.error("Error loading projects:", error);
    }
}

loadProjects();