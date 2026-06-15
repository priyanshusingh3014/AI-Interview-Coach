document.documentElement.classList.add("has-js");

const scrollProgress = document.createElement("div");
scrollProgress.className = "scroll-progress-bar";
scrollProgress.setAttribute("aria-hidden", "true");
document.body.appendChild(scrollProgress);

const updatePageMotion = () => {
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
    const progress = maxScroll > 0 ? Math.min((scrollTop / maxScroll) * 100, 100) : 0;

    document.body.classList.toggle("is-scrolled", scrollTop > 12);
    scrollProgress.style.width = `${progress}%`;
};

window.addEventListener("scroll", updatePageMotion, { passive: true });
window.addEventListener("resize", updatePageMotion);
updatePageMotion();

const revealTargets = document.querySelectorAll([
    ".website-section",
    ".website-stats",
    ".track-strip",
    ".final-cta",
    ".dashboard-hero",
    ".stats-grid",
    ".section-panel",
    ".split-layout",
    ".interview-stage",
    ".result-hero",
    ".score-dashboard",
    ".result-grid",
    ".report-hero",
    ".page-header",
    ".auth-grid"
].join(","));

if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("reveal-visible");
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.14, rootMargin: "0px 0px -40px 0px" });

    revealTargets.forEach((target) => {
        target.classList.add("scroll-reveal");
        revealObserver.observe(target);
    });
} else {
    revealTargets.forEach((target) => target.classList.add("reveal-visible"));
}

const answerBox = document.querySelector("textarea[name='user_answer']");
const answerForm = document.querySelector(".answer-form");
const autosaveStatus = document.querySelector("[data-autosave-status]");

if (answerBox) {
    const counter = document.createElement("p");
    const draftKey = `interview-draft:${window.location.pathname}`;
    counter.className = "answer-count";
    answerBox.insertAdjacentElement("afterend", counter);

    const savedDraft = localStorage.getItem(draftKey);
    if (savedDraft && !answerBox.value.trim()) {
        answerBox.value = savedDraft;
    }

    const updateCounter = () => {
        const words = answerBox.value.trim().split(/\s+/).filter(Boolean).length;
        counter.textContent = `${words} words`;
        counter.classList.toggle("is-active", words > 0);
    };

    let saveTimer;
    answerBox.addEventListener("input", () => {
        updateCounter();
        if (autosaveStatus) {
            autosaveStatus.textContent = "Saving draft...";
        }
        window.clearTimeout(saveTimer);
        saveTimer = window.setTimeout(() => {
            localStorage.setItem(draftKey, answerBox.value);
            if (autosaveStatus) {
                autosaveStatus.textContent = "Draft saved on this browser.";
            }
        }, 300);
    });

    answerBox.addEventListener("keydown", (event) => {
        if (event.ctrlKey && event.key === "Enter" && answerForm) {
            event.preventDefault();
            answerForm.requestSubmit();
        }
    });

    if (answerForm) {
        answerForm.addEventListener("submit", () => {
            localStorage.removeItem(draftKey);
        });
    }

    updateCounter();
}

const timerCard = document.querySelector("[data-question-timer]");

if (timerCard) {
    const timerValue = timerCard.querySelector(".timer-value");
    let remaining = Number(timerCard.dataset.questionTimer || 180);

    const renderTimer = () => {
        const minutes = String(Math.floor(remaining / 60)).padStart(2, "0");
        const seconds = String(remaining % 60).padStart(2, "0");
        timerValue.textContent = `${minutes}:${seconds}`;
        timerCard.classList.toggle("is-warning", remaining <= 60 && remaining > 20);
        timerCard.classList.toggle("is-danger", remaining <= 20);
    };

    renderTimer();
    window.setInterval(() => {
        if (remaining > 0) {
            remaining -= 1;
            renderTimer();
        }
    }, 1000);
}

document.querySelectorAll("[data-copy-target]").forEach((button) => {
    button.addEventListener("click", async () => {
        const target = document.querySelector(button.dataset.copyTarget);
        if (!target) return;

        const originalText = button.textContent;
        try {
            await navigator.clipboard.writeText(target.textContent.trim());
            button.textContent = "Copied";
        } catch {
            button.textContent = "Copy failed";
        }
        window.setTimeout(() => {
            button.textContent = originalText;
        }, 1200);
    });
});

document.querySelectorAll("[data-print-report]").forEach((button) => {
    button.addEventListener("click", () => window.print());
});

const historySearch = document.querySelector("[data-history-search]");

if (historySearch) {
    const items = Array.from(document.querySelectorAll("[data-history-item]"));
    const emptyState = document.querySelector("[data-history-empty]");

    historySearch.addEventListener("input", () => {
        const query = historySearch.value.trim().toLowerCase();
        let visibleCount = 0;

        items.forEach((item) => {
            const isMatch = item.textContent.toLowerCase().includes(query);
            item.classList.toggle("is-hidden", !isMatch);
            if (isMatch) visibleCount += 1;
        });

        if (emptyState) {
            emptyState.classList.toggle("is-hidden", visibleCount !== 0);
        }
    });
}

document.querySelectorAll("input[type='password']").forEach((input) => {
    const wrapper = document.createElement("div");
    wrapper.className = "password-field";
    input.parentNode.insertBefore(wrapper, input);
    wrapper.appendChild(input);

    const toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "password-toggle";
    toggle.setAttribute("aria-label", "Show password");
    toggle.innerHTML = `
        <svg viewBox="0 0 24 24" aria-hidden="true">
            <path d="M2.5 12s3.5-6 9.5-6 9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6Z"></path>
            <circle cx="12" cy="12" r="3"></circle>
        </svg>
    `;

    toggle.addEventListener("click", () => {
        const isHidden = input.type === "password";
        input.type = isHidden ? "text" : "password";
        toggle.setAttribute("aria-label", isHidden ? "Hide password" : "Show password");
        toggle.classList.toggle("is-visible", isHidden);
    });

    wrapper.appendChild(toggle);
});

const roleSelect = document.querySelector("[data-role-select]");
const rolePicker = document.querySelector("[data-role-picker]");
const startForm = document.querySelector("[data-start-form]");
const launchButton = document.querySelector("[data-launch-button]");
const roleError = document.querySelector("[data-role-error]");

if (roleSelect && rolePicker) {
    const fieldWrapper = roleSelect.closest("p");
    if (fieldWrapper) {
        fieldWrapper.classList.add("native-role-select-field");
    }

    const makeInitials = (label) => label
        .split(/\s+/)
        .filter(Boolean)
        .slice(0, 2)
        .map((word) => word[0])
        .join("")
        .toUpperCase();

    Array.from(roleSelect.options).forEach((option, index) => {
        if (!option.value) return;

        const card = document.createElement("button");
        card.type = "button";
        card.className = "role-option-card";
        card.setAttribute("aria-pressed", "false");
        card.style.setProperty("--delay", `${Math.min(index, 12) * 35}ms`);
        card.dataset.value = option.value;
        card.innerHTML = `
            <span class="role-option-icon">${makeInitials(option.textContent)}</span>
            <strong>${option.textContent}</strong>
            <span class="role-option-status">Selected</span>
        `;

        const syncSelected = () => {
            const isSelected = roleSelect.value === option.value;
            card.classList.toggle("is-selected", isSelected);
            card.setAttribute("aria-pressed", String(isSelected));
        };

        card.addEventListener("click", () => {
            roleSelect.value = roleSelect.value === option.value ? "" : option.value;
            roleSelect.dispatchEvent(new Event("change", { bubbles: true }));
            if (roleSelect.value && roleError) {
                roleError.classList.add("is-hidden");
            }
        });

        roleSelect.addEventListener("change", syncSelected);
        rolePicker.appendChild(card);
        syncSelected();
    });
}

if (startForm) {
    startForm.addEventListener("submit", (event) => {
        if (roleSelect && !roleSelect.value) {
            event.preventDefault();
            if (roleError) {
                roleError.classList.remove("is-hidden");
            }
            if (rolePicker) {
                rolePicker.scrollIntoView({ behavior: "smooth", block: "center" });
            }
            return;
        }

        if (launchButton) {
            launchButton.disabled = true;
            launchButton.textContent = "Launching interview...";
            launchButton.classList.add("is-loading");
        }
    });
}
