/* SaveStack site script: navigation, calculator, contact form. No dependencies. */
(function () {
  "use strict";

  /* ---------- Navigation ---------- */
  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("site-nav");
  var toggles = Array.prototype.slice.call(document.querySelectorAll(".dd-toggle"));

  function closeDropdown(btn) {
    btn.setAttribute("aria-expanded", "false");
    var dd = document.getElementById(btn.getAttribute("aria-controls"));
    if (dd) dd.classList.remove("open");
  }
  function closeAll(except) {
    toggles.forEach(function (b) { if (b !== except) closeDropdown(b); });
  }
  toggles.forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = btn.getAttribute("aria-expanded") === "true";
      closeAll(btn);
      btn.setAttribute("aria-expanded", String(!open));
      var dd = document.getElementById(btn.getAttribute("aria-controls"));
      if (dd) dd.classList.toggle("open", !open);
    });
  });
  // Close dropdowns when focus leaves the nav item
  document.querySelectorAll(".nav-item").forEach(function (item) {
    item.addEventListener("focusout", function (e) {
      if (!item.contains(e.relatedTarget)) {
        var b = item.querySelector(".dd-toggle");
        if (b && window.matchMedia("(min-width: 1081px)").matches) closeDropdown(b);
      }
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest || !e.target.closest(".nav-item")) closeAll();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var openBtn = toggles.filter(function (b) { return b.getAttribute("aria-expanded") === "true"; })[0];
    if (openBtn) { closeDropdown(openBtn); openBtn.focus(); return; }
    if (menuBtn && menuBtn.getAttribute("aria-expanded") === "true") { setMenu(false); menuBtn.focus(); }
  });
  function setMenu(open) {
    if (!menuBtn || !nav) return;
    menuBtn.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("open", open);
    var label = menuBtn.querySelector("span");
    var icon = menuBtn.querySelector("use");
    if (label) label.textContent = open ? "Close" : "Menu";
    if (icon) icon.setAttribute("href", open ? "#i-close" : "#i-menu");
  }
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      setMenu(menuBtn.getAttribute("aria-expanded") !== "true");
    });
    // Close the mobile menu after choosing an in-page link
    nav.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a");
      if (a && a.getAttribute("href").indexOf("#") !== -1) setMenu(false);
    });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  /* ---------- Calculator ---------- */
  var calc = document.querySelector("[data-calc]");
  if (calc) {
    var money = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
    var fields = ["c-exp", "c-red", "c-mar"].map(function (id) {
      var input = document.getElementById(id);
      return { input: input, range: document.getElementById(id + "-r"), min: parseFloat(input.dataset.min), max: parseFloat(input.dataset.max), last: null };
    });

    function parse(str) {
      var n = parseFloat(String(str).replace(/[^0-9.\-]/g, ""));
      return isFinite(n) ? n : NaN;
    }
    function clamp(n, f) { return Math.min(f.max, Math.max(f.min, n)); }
    function value(f) {
      var n = parse(f.input.value);
      if (isNaN(n)) return f.last !== null ? f.last : f.min; // blank or invalid: keep last good value
      return clamp(n, f);
    }
    function fmtInput(f, n) {
      return f.input.id === "c-exp" ? n.toLocaleString("en-US", { maximumFractionDigits: 2 }) : String(Math.round(n * 100) / 100);
    }

    var liveTimer;
    function compute(announce) {
      var exp = value(fields[0]), red = value(fields[1]), mar = value(fields[2]);
      fields[0].last = exp; fields[1].last = red; fields[2].last = mar;
      var gross = exp * 12 * (red / 100);
      var fee = gross * 0.5;
      var kept = gross - fee;
      var sales = mar > 0 ? kept / (mar / 100) : 0;
      var out = { gross: gross, fee: fee, kept: kept, sales: sales };
      Object.keys(out).forEach(function (k) {
        var el = calc.querySelector('[data-out="' + k + '"]');
        if (el) el.textContent = money.format(isFinite(out[k]) ? out[k] : 0);
      });
      var maxv = Math.max(kept, sales, 1);
      calc.querySelector('[data-bar="kept"]').style.width = (kept > 0 ? Math.max(1, (kept / maxv) * 100) : 0) + "%";
      calc.querySelector('[data-bar="sales"]').style.width = (sales > 0 ? Math.max(1, (sales / maxv) * 100) : 0) + "%";
      if (announce) {
        clearTimeout(liveTimer);
        liveTimer = setTimeout(function () {
          calc.querySelector("[data-live]").textContent =
            "Savings retained after fee " + money.format(kept) + " per year. Equivalent additional sales " + money.format(sales) + " per year.";
        }, 700);
      }
    }

    fields.forEach(function (f) {
      f.last = value(f);
      f.input.addEventListener("input", function () {
        var n = parse(f.input.value);
        if (!isNaN(n) && f.range) f.range.value = String(Math.min(n, parseFloat(f.range.max)));
        compute(true);
      });
      f.input.addEventListener("blur", function () {
        var n = value(f);
        f.input.value = fmtInput(f, n);
        compute(false);
      });
      if (f.range) {
        f.range.addEventListener("input", function () {
          f.input.value = fmtInput(f, clamp(parseFloat(f.range.value), f));
          compute(true);
        });
      }
    });
    compute(false);
  }

  /* ---------- Contact form ---------- */
  var form = document.getElementById("contact-form");
  if (form) {
    var status = form.querySelector(".form-status");
    var submit = form.querySelector('button[type="submit"]');
    var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

    function setError(input, msg) {
      var err = document.getElementById("e-" + input.id.replace("f-", ""));
      input.setAttribute("aria-invalid", msg ? "true" : "false");
      if (err) err.textContent = msg || "";
    }
    function validate() {
      var first = null;
      [["f-name", "Please enter your name."], ["f-company", "Please enter your company."], ["f-email", "Please enter your work email."]].forEach(function (pair) {
        var input = document.getElementById(pair[0]);
        var v = input.value.trim();
        var msg = "";
        if (!v) msg = pair[1];
        else if (input.type === "email" && !emailRe.test(v)) msg = "Please enter a valid email address, like name@company.com.";
        setError(input, msg);
        if (msg && !first) first = input;
      });
      return first;
    }
    form.querySelectorAll("input[required]").forEach(function (input) {
      input.addEventListener("blur", function () { if (input.getAttribute("aria-invalid") === "true") validate(); });
    });

    function showStatus(kind, msg) {
      status.className = "form-status " + kind;
      status.textContent = msg;
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      showStatus("", "");
      var bad = validate();
      if (bad) { bad.focus(); return; }
      if (form.querySelector('[name="_gotcha"]').value) return; // bot

      var data = {
        name: form.name.value.trim(),
        company: form.company.value.trim(),
        email: form.email.value.trim(),
        phone: form.phone.value.trim(),
        message: form.message.value.trim(),
        _subject: "SaveStack website inquiry from " + form.company.value.trim()
      };
      var endpoint = form.getAttribute("data-endpoint");

      if (!endpoint) {
        // Fallback until the form service is connected: open a pre-filled email.
        var body = "Name: " + data.name + "\nCompany: " + data.company + "\nEmail: " + data.email +
          (data.phone ? "\nPhone: " + data.phone : "") + (data.message ? "\n\n" + data.message : "");
        window.location.href = "mailto:info@savestack.com?subject=" + encodeURIComponent(data._subject) + "&body=" + encodeURIComponent(body);
        showStatus("ok", "Your email app should open with your message ready to send. If it doesn't, email info@savestack.com or call 513-655-6268.");
        return;
      }

      submit.disabled = true;
      var oldLabel = submit.textContent;
      submit.textContent = "Sending...";
      fetch(endpoint, {
        method: "POST",
        headers: { "Accept": "application/json", "Content-Type": "application/json" },
        body: JSON.stringify(data)
      }).then(function (res) {
        if (res.ok) return res;
        // Formspree returns { errors: [{ field, message, code }] } on validation problems
        return res.json().catch(function () { return {}; }).then(function (body) {
          var errs = (body && body.errors) || [];
          var first = null;
          errs.forEach(function (er) {
            var input = er.field && form.querySelector('[name="' + er.field + '"]');
            if (input && document.getElementById("e-" + input.id.replace("f-", ""))) {
              setError(input, er.message || "Please check this field.");
              if (!first) first = input;
            }
          });
          var err = new Error("formspree " + res.status);
          err.field = first;
          throw err;
        });
      }).then(function () {
        form.reset();
        showStatus("ok", "Thanks. We received your message and will be in touch soon.");
        status.focus();
      }).catch(function (err) {
        if (err && err.field) {
          showStatus("err", "Please check the highlighted field and try again.");
          err.field.focus();
          return;
        }
        showStatus("err", "Sorry, your message didn't go through. Please try again, or email info@savestack.com or call 513-655-6268.");
        status.focus();
      }).then(function () {
        submit.disabled = false;
        submit.textContent = oldLabel;
      });
    });
  }
})();
