"""Page content for SaveStack marketing pages. Plain copy, no invented claims.

Each entry: path -> dict(title, description, body) where body is built from
layout helpers. Keep copy consistent with the homepage brief:
- 50% of realized recurring savings for three years, no upfront fees (standard engagement)
- 27% is a historical average on renegotiated expenses only
- start with existing vendors; no required switches; no promised results
"""
from layout import (page_hero, item_list, checklist, prose, steps_block, fee_strip, faq,
                    cta_band, card_grid, contact_form_html, PHONE_DISPLAY, PHONE_TEL, EMAIL)

# ---------------------------------------------------------------- shared FAQ
FAQ_CORE = [
    ("Do I have to change vendors?",
     "No. We prioritize negotiating better pricing with the providers you already trust. If another vendor offers an opportunity, we'll present it for your review. We don't proceed with a vendor change without your approval."),
    ("Can you negotiate while we're under contract?",
     "Yes, we can evaluate and negotiate contracts already in term. Opportunities depend on the provider, contract terms and circumstances; some may need to wait until renewal."),
    ("How much time will this take?",
     "We handle most of the research, analysis and negotiation. You'll provide available records, review recommendations, approve decisions and coordinate any internal changes. The time required depends on the scope you choose."),
    ("How do you get paid?",
     "Our standard recurring savings engagement has no upfront fees and a 50% share of realized savings for three years. Other procurement engagements may have different agreed terms. No savings, no fee for standard cost reduction."),
]

PAGES = {}


def add(path, title, description, body, **kw):
    PAGES[path] = dict(title=title, description=description, body=body, **kw)


# ================================================================ SOLUTIONS
SOLUTION_CARDS = [
    ("/cost-reduction-services", "Cost Reduction Services",
     "Our core engagement. We review your recurring bills, benchmark pricing and negotiate better rates, starting with the vendors you already use."),
    ("/technology-expense-management", "Telecom &amp; Technology Costs",
     "Internet, phone systems, mobile plans, software subscriptions and IT services. Often the most practical place to start."),
    ("/utility-bill-auditing", "Utility Bill Auditing",
     "A line-by-line review of electric, gas, water and related bills for billing errors, rate issues and savings opportunities."),
    ("/solutions#facilities", "Facilities Cost Reduction",
     "Waste hauling, janitorial, landscaping, pest control, security monitoring and other recurring facility services."),
    ("/it-expense-management", "IT Expense Management",
     "Managed IT services, hardware leases, cloud hosting, licensing and cybersecurity tools."),
    ("/contract-lifecycle-management", "Contract Renewals &amp; Negotiation",
     "We review terms and renewal dates on the contracts we negotiate, so better pricing doesn't quietly slip away."),
    ("/vendor-management", "Vendor Support",
     "Ongoing support with the vendors whose costs we reduce under contract."),
    ("/billing-consolidation", "Billing Consolidation",
     "How SaveStack thinks about simplifying bills and vendors, and what we do instead of a billing platform."),
]

add("/solutions",
    "Solutions | SaveStack Cost Reduction & Procurement",
    "SaveStack lowers recurring operating costs for Cincinnati and Northern Kentucky businesses: telecom, technology, utilities, facilities and more. No upfront fees.",
    "\n".join([
        page_hero("Solutions", "Lower pricing on the bills you already pay.",
                  ["SaveStack is an outsourced procurement and contract negotiation team. We review recurring expenses, compare what you pay against historical pricing and available agreements, and negotiate better rates on your behalf.",
                   "We start with your existing providers. No required vendor changes, and no upfront fees for our standard cost reduction engagement."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions")]),
        card_grid(SOLUTION_CARDS, band="band-white", h2="Where we help", eyebrow="What we do"),
        item_list("Facilities cost reduction", "Facility services add up quietly.",
                  "Recurring facility contracts often renew year after year without anyone checking the price. We review them alongside your other operating expenses.",
                  [("Waste &amp; recycling", "Hauling frequency, container sizes, fuel and environmental surcharges, and contract terms."),
                   ("Janitorial &amp; cleaning", "Scope of service compared with what you're billed for."),
                   ("Landscaping &amp; snow removal", "Seasonal and annual service agreements."),
                   ("Pest control", "Service frequency and recurring pricing."),
                   ("Security &amp; monitoring", "Alarm monitoring, access control and fire monitoring lines."),
                   ("Uniforms, mats &amp; linens", "Rental agreements, delivery charges and add-on fees.")],
                  band="band-ivory", sid="facilities"),
        steps_block(band="band-white"),
        fee_strip(),
        cta_band(),
    ]))

# ---------------------------------------------------------------- cost reduction
add("/cost-reduction-services",
    "Cost Reduction Services | SaveStack | Cincinnati & NKY",
    "Professional cost reduction for Cincinnati and Northern Kentucky businesses. We negotiate lower pricing on recurring bills using pricing data, purchasing power and expert negotiation. No savings, no fee.",
    "\n".join([
        page_hero("Cost reduction services", "Same business. Lower bills.",
                  ["SaveStack is your outsourced procurement and contract negotiation team. We lower the recurring bills and fees your business already pays, using decades of pricing intelligence, purchasing power and expert negotiations.",
                   "A business can have its budget under control and still pay more than necessary. We bring market pricing insight to your side of the table."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions"), ("/cost-reduction-services", "Cost Reduction Services")],
                  image=("/assets/img/cincinnati-skyline-1280.webp", "", 1280, 853)),
        item_list("Three advantages", "Better pricing, without disrupting your business.", None,
                  [("Pricing intelligence", "We and our partners maintain proprietary databases of historical pricing. We use that knowledge to evaluate what businesses are paying and identify opportunities."),
                   ("Purchasing power", "Group purchasing agreements, bulk pricing relationships and a network of vendor partnerships give us access to pricing that may not be available to businesses negotiating alone."),
                   ("Expert negotiation", "Contract negotiation is our specialty. We negotiate on your behalf, including evaluating opportunities within existing contract terms.")],
                  band="band-white", cols=3),
        checklist("What we review", "The bills you already pay.",
                  "We look for opportunities across recurring operating expenses, including:",
                  ["Telecom &amp; internet", "Software &amp; SaaS", "Merchant processing fees", "Shipping &amp; logistics",
                   "Utilities &amp; energy", "Waste management", "Facilities &amp; office services", "Security &amp; IT services"],
                  band="band-ivory",
                  note="Not sure where to start? Telecom and internet are often a practical first place to look."),
        item_list("The SaveStack Savings Spectrum", "Change your pricing. Not necessarily your vendors.",
                  "Not every savings opportunity is worth disrupting your business. We classify each one by effort and operational impact so you can decide.",
                  [("Green: Optimize (low effort)", "Your pricing may already be excellent. We may negotiate further improvements with minimal disruption, or recommend leaving a good contract alone."),
                   ("Yellow: Evaluate (moderate effort)", "There may be better pricing. We explore options with your existing provider and compare alternatives so you can weigh staying against switching."),
                   ("Red: Transform (higher effort)", "Some opportunities require capital investment, a vendor transition or operational changes. We evaluate savings, implementation costs and payback before you decide.")],
                  band="band-white", cols=3),
        steps_block(band="band-ivory"),
        fee_strip(),
        faq([("What if we've already negotiated our contracts?",
              "That's a great starting point. We compare pricing against historical data and available agreements. If you're already getting excellent pricing, we may recommend leaving it alone.")] + FAQ_CORE),
        cta_band(),
    ]))

# ---------------------------------------------------------------- telecom & tech
add("/technology-expense-management",
    "Telecom & Technology Cost Reduction | SaveStack",
    "Lower your business internet, phone, mobile, software and IT service costs. SaveStack benchmarks pricing and negotiates with your current providers first. Cincinnati & Northern Kentucky.",
    "\n".join([
        page_hero("Telecom &amp; technology costs", "Lower pricing on the technology you depend on.",
                  ["Internet circuits, phone systems, mobile plans and software subscriptions are some of the most common recurring bills a business pays. They are also some of the easiest to overpay for, because pricing varies widely for comparable service.",
                   "We benchmark what you pay, then negotiate with your current providers first."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions"), ("/technology-expense-management", "Telecom &amp; Technology Costs")]),
        checklist("What we review", "Common technology expenses we look at.", None,
                  ["Business internet, fiber and dedicated circuits", "Phone systems, VoIP and long distance", "Mobile phones and data plans",
                   "Software and SaaS subscriptions", "Managed IT and support contracts", "Cloud hosting and backup",
                   "Security, firewall and monitoring services", "Copier and print agreements"],
                  band="band-white",
                  note="Telecom and internet are often a practical first place to look. Pricing for comparable service can vary from one business to the next."),
        prose("Why technology pricing drifts.",
              ["Technology contracts often start with promotional pricing and then renew at higher rates. Services get added over time and old ones are rarely removed. Plans that made sense three years ago may not match how your team works today.",
               "We review current bills and contracts, compare them against historical pricing data, and identify where better pricing or a better-fitting plan may be available. Many opportunities can be pursued with your existing provider. If an alternative is worth considering, we present it for your review. Nothing changes without your approval."],
              band="band-ivory", eyebrow="The problem"),
        steps_block(band="band-white"),
        fee_strip(),
        faq(FAQ_CORE),
        cta_band(),
    ]))

add("/it-expense-management",
    "IT Expense Management | SaveStack",
    "SaveStack reviews managed IT, hardware leases, licensing, cloud and cybersecurity costs and negotiates better pricing. Serving Cincinnati and Northern Kentucky.",
    "\n".join([
        page_hero("IT expense management", "Pay the right price for IT services.",
                  ["Managed IT agreements, hardware leases, licensing and cloud services tend to grow as a business grows. We review what you're paying, compare it against available pricing and negotiate on your behalf.",
                   "Looking for internet, phone and mobile costs? See <a href=\"/technology-expense-management\">Telecom &amp; Technology Costs</a>."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions"), ("/it-expense-management", "IT Expense Management")]),
        checklist("What we review", "IT expenses we commonly look at.", None,
                  ["Managed service provider (MSP) agreements", "Hardware and equipment leases", "Software licensing and renewals",
                   "Cloud hosting, storage and backup", "Cybersecurity and monitoring tools", "Help desk and support contracts"],
                  band="band-white"),
        prose("Better pricing without changing how you work.",
              ["You keep the tools and partners your team relies on. We look for pricing and contract improvements first, and we flag licenses or services that may no longer be needed for your review.",
               "Every recommendation is categorized by the <a href=\"/#spectrum\">Savings Spectrum</a>, so you can see the effort and impact before you decide."],
              band="band-ivory"),
        steps_block(band="band-white"),
        fee_strip(),
        cta_band(),
    ]))

# ---------------------------------------------------------------- utilities
add("/utility-bill-auditing",
    "Utility Bill Auditing | SaveStack | Cincinnati & NKY",
    "SaveStack reviews business electric, gas, water and waste bills for billing errors, rate issues and savings opportunities. No upfront fees for standard engagements.",
    "\n".join([
        page_hero("Utility bill auditing", "A second look at every utility bill.",
                  ["Utility bills are complex, and errors are easy to miss. We review your electric, gas, water and related bills line by line, look at the rates and charges you're billed under, and identify opportunities to lower what you pay.",
                   "Where supply options or rate changes are available, we lay them out for your review."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions"), ("/utility-bill-auditing", "Utility Bill Auditing")]),
        checklist("What we review", "Utility costs we look at.", None,
                  ["Electric service and supply", "Natural gas", "Water and sewer", "Waste and recycling",
                   "Taxes, fees and surcharges on each bill", "Rate classifications and billing history"],
                  band="band-white"),
        item_list("What we look for", "Where utility savings usually come from.", None,
                  [("Billing errors", "Misapplied charges, duplicate fees and meter or account issues."),
                   ("Rate and tariff fit", "Whether your account is billed under the most appropriate rate for how you use energy."),
                   ("Supply pricing", "Where choice is available, how your supply pricing compares to available options."),
                   ("Ongoing review", "We continue supporting the vendors whose costs we reduce under contract.")],
                  band="band-ivory"),
        steps_block(band="band-white"),
        fee_strip(),
        faq(FAQ_CORE[1:]),
        cta_band(),
    ]))

# ---------------------------------------------------------------- vendor mgmt
add("/vendor-management",
    "Vendor Support | SaveStack",
    "After SaveStack negotiates better pricing, we continue supporting the vendors whose costs we reduce under contract. Cincinnati and Northern Kentucky.",
    "\n".join([
        page_hero("Vendor management", "We stay involved after the negotiation.",
                  ["Better pricing only matters if it holds. When we reduce a vendor's cost under contract, we continue supporting that vendor relationship for you during the engagement.",
                   "SaveStack is not a vendor management software platform. It's people who know the pricing and the providers."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions"), ("/vendor-management", "Vendor Management")]),
        checklist("Ongoing support", "What ongoing vendor support can include.",
                  "Support covers the vendors whose costs we reduce under contract. Scope is agreed in your engagement.",
                  ["Checking that negotiated pricing shows up on your bills", "Raising billing issues with the vendor",
                   "Keeping track of renewal dates for negotiated contracts", "Reviewing new offers or changes from those vendors"],
                  band="band-white"),
        steps_block(band="band-ivory"),
        fee_strip(),
        cta_band(),
    ]))

# ---------------------------------------------------------------- billing consolidation
add("/billing-consolidation",
    "Billing Consolidation | SaveStack",
    "How SaveStack approaches billing consolidation: we focus on lowering what you pay, and we review vendor and account consolidation as part of a cost reduction engagement.",
    "\n".join([
        page_hero("Billing consolidation", "Fewer surprises. Lower bills.",
                  ["Many businesses look for billing consolidation because their vendor bills are hard to keep track of. SaveStack's focus is lowering what you pay. Your bills continue to come from your providers, and you stay in control of payments.",
                   "Where combining accounts, services or vendors makes sense, we evaluate it as part of a cost reduction review and present it for your approval."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions"), ("/billing-consolidation", "Billing Consolidation")]),
        item_list("What we do instead", "Simpler, and less expensive.", None,
                  [("Account and service cleanup", "We look for duplicate accounts, unused services and overlapping vendors that can be combined or removed with your approval."),
                   ("Better pricing", "We negotiate pricing on the recurring bills you already pay, starting with your existing providers."),
                   ("Ongoing support", "We continue supporting the vendors whose costs we reduce under contract.")],
                  band="band-white", cols=3),
        card_grid([s for s in SOLUTION_CARDS if s[0] in ("/cost-reduction-services", "/technology-expense-management", "/utility-bill-auditing")],
                  band="band-ivory", h2="Related services"),
        cta_band(),
    ]))

# ---------------------------------------------------------------- contracts
add("/contract-lifecycle-management",
    "Contract Renewals & Negotiation | SaveStack",
    "SaveStack reviews vendor contract terms and renewal dates and negotiates better pricing, including contracts already in term. Cincinnati and Northern Kentucky.",
    "\n".join([
        page_hero("Contracts", "Don't let renewals set your prices.",
                  ["Auto-renewals and price increases often happen quietly. As part of a cost reduction engagement, we review contract terms, renewal dates and pricing, and we negotiate on your behalf.",
                   "We can evaluate contracts already in term. Opportunities depend on the provider, the contract and the circumstances; some may need to wait until renewal."],
                  crumb_items=[("/", "Home"), ("/solutions", "Solutions"), ("/contract-lifecycle-management", "Contracts")]),
        checklist("What we review", "What we look at in a contract.", None,
                  ["Current pricing compared with historical and available pricing", "Term length and renewal dates",
                   "Auto-renewal and notice requirements", "Price increase clauses", "Early termination terms", "Services you pay for but may not use"],
                  band="band-white",
                  note="We don't promise that a contract can be changed mid-term or without penalties. We tell you what we find and what it would take."),
        steps_block(band="band-ivory"),
        fee_strip(),
        cta_band(),
    ]))

# ================================================================ INDUSTRIES
IND = [
    # slug, card title, nav-ish title, meta description, hero h1, intro, expenses list, note
    ("manufacturing-light-industrial", "Manufacturing &amp; Light Industrial",
     "Lower recurring operating costs for manufacturers and light industrial companies in Cincinnati and Northern Kentucky. Utilities, waste, telecom, freight and more.",
     "Lower operating costs without touching production.",
     "Plants and warehouses carry a long list of recurring bills: energy, waste, freight, telecom and facility services. We review them, benchmark pricing and negotiate with your current providers first, so your team can stay focused on production.",
     ["Utilities and energy across facilities", "Waste, scrap and recycling hauling", "Freight, shipping and logistics", "Telecom, internet and phone systems",
      "Uniform, mat and facility services", "Security, monitoring and access control", "Software and SaaS subscriptions", "Merchant processing fees"]),
    ("construction-trade", "Construction &amp; Trades",
     "SaveStack helps contractors and trade businesses in Cincinnati and Northern Kentucky lower recurring costs on mobile plans, software, waste hauling, utilities and more.",
     "Protect your margins on the bills behind every job.",
     "Project margins are tight, and overhead is easy to overlook while crews are busy. We review the recurring costs behind your business and negotiate better pricing, starting with the vendors you already use.",
     ["Mobile phones and data plans for crews", "Office and yard utilities", "Waste and roll-off hauling", "Estimating, project and accounting software",
      "Internet and phone systems", "Shipping and deliveries", "Security and monitoring", "Merchant processing fees"]),
    ("commercial-property-management", "Commercial Property Management",
     "Lower common-area utilities, waste, janitorial, landscaping and building service costs across your commercial portfolio. SaveStack serves Cincinnati and Northern Kentucky.",
     "Lower operating expenses across your properties.",
     "Building operating costs affect tenants, owners and net operating income. We review recurring service contracts and utility costs across your properties, compare pricing and negotiate better rates with your existing providers first.",
     ["Common-area electric, gas and water", "Waste and recycling hauling", "Janitorial services", "Landscaping and snow removal",
      "Security, access control and fire monitoring", "Building internet and phone lines", "Pest control", "Property management software"]),
    ("apartment-property-managers", "Apartment Property Managers",
     "SaveStack helps apartment communities in Cincinnati and Northern Kentucky lower common-area utilities, waste, internet, software and service costs.",
     "Lower costs at every community you manage.",
     "Every recurring bill at a community affects its bottom line. We review common-area utilities, service agreements and software costs, benchmark pricing and negotiate on your behalf, without disrupting residents or your team.",
     ["Common-area utilities", "Waste, recycling and valet trash", "Internet, cable and bulk service agreements", "Property management and resident software",
      "Payment processing for rent", "Landscaping and snow removal", "Pest control", "Access control and security"]),
    ("architechture-civil-engineering", "Architecture &amp; Engineering",
     "SaveStack helps architecture and engineering firms in Cincinnati and Northern Kentucky lower software, printing, IT, telecom and office costs.",
     "Lower overhead for design and engineering firms.",
     "Design and engineering software, print equipment and IT services are essential, and they're expensive. We review what your firm pays for them, compare pricing and negotiate better terms, so more of your fees stay in the business.",
     ["Design and engineering software licenses", "Plotters, copiers and print leases", "Managed IT and cloud storage", "Internet and phone systems",
      "Mobile phones and data plans", "Shipping and courier services", "Office utilities", "Security and monitoring"]),
    ("law-firms", "Law Firms",
     "SaveStack helps law firms in Cincinnati and Northern Kentucky lower costs on legal research and practice software, IT, telecom, print, shredding and office services.",
     "Lower overhead for your firm.",
     "Every dollar of overhead comes out of partner profit. We review your firm's recurring expenses, benchmark pricing and negotiate with your current providers, with confidentiality agreed before we review any records.",
     ["Legal research and practice management subscriptions", "Copier and print leases", "Managed IT and cybersecurity", "Internet and phone systems",
      "Document storage and shredding", "Payment processing", "Courier and shipping", "Office utilities and services"]),
    ("non-profits", "Nonprofits",
     "SaveStack helps nonprofits in Cincinnati and Northern Kentucky lower recurring operating costs so more of every dollar goes to the mission. No upfront fees.",
     "More of every dollar for your mission.",
     "Lower operating costs mean more resources for programs. We review your organization's recurring bills, compare pricing and negotiate better rates, with no upfront fees for our standard cost reduction engagement.",
     ["Internet and phone systems", "Donor management and other software", "Donation and payment processing fees", "Utilities and energy",
      "Copier and print leases", "Waste and recycling", "Facility services", "Mobile phones and data plans"]),
    ("co-working-flexspace", "Co-Working &amp; Flex Space",
     "SaveStack helps co-working and flex space operators in Cincinnati and Northern Kentucky lower internet, utilities, facility service and payment processing costs.",
     "Lower the cost of running your space.",
     "Members expect fast internet, clean space and smooth access. Those services carry recurring costs that are worth a second look. We review them, benchmark pricing and negotiate with your current providers first.",
     ["Internet bandwidth and circuits", "Utilities and energy", "Janitorial and facility services", "Access control and security",
      "Membership and booking software", "Payment processing fees", "Waste and recycling", "Breakroom and coffee services"]),
    ("private-k-12-schools-charter-network-schools", "Private K-12 &amp; Charter Schools",
     "SaveStack helps private and charter schools in Cincinnati and Northern Kentucky lower utilities, internet, software and facility service costs.",
     "Lower operating costs. Protect classroom budgets.",
     "Schools carry many of the same recurring bills as any business, often across multiple buildings. We review utilities, technology and facility services, benchmark pricing and negotiate on your behalf.",
     ["Internet and phone systems", "Education software subscriptions", "Utilities and energy", "Waste and recycling",
      "Copier and print leases", "Facility and janitorial services", "Security and monitoring", "Tuition payment processing"]),
    ("restaurant-groups", "Restaurant Groups",
     "SaveStack helps restaurant groups in Cincinnati and Northern Kentucky lower merchant processing, utilities, waste, linen and technology costs across locations.",
     "Lower costs across every location.",
     "Restaurant margins leave little room for overpaying on recurring bills. We review processing fees, utilities and service contracts across your locations, benchmark pricing and negotiate better rates.",
     ["Merchant and card processing fees", "Utilities and energy", "Waste and grease hauling", "Linen and uniform services",
      "POS and restaurant software", "Internet and phone systems", "Pest control", "Hood cleaning and facility services"]),
    ("franchisors", "Franchisors",
     "SaveStack helps franchisors in the Cincinnati and Northern Kentucky region review recurring costs for corporate operations and evaluate cost opportunities across their networks.",
     "Better pricing for corporate and your network.",
     "Franchisors manage recurring costs at corporate and influence costs across their system. We review corporate expenses and can evaluate where vendor pricing or purchasing programs may benefit franchisees.",
     ["Merchant processing", "Telecom and internet", "Software and SaaS subscriptions", "Shipping and logistics",
      "Utilities and energy", "Waste and facility services", "Security and monitoring", "Print and marketing supplies"]),
]

for slug, name, desc, h1, intro, expenses in IND:
    path = f"/industries/{slug}"
    plain = name.replace("&amp;", "&")
    add(path,
        f"{plain} Cost Reduction | SaveStack",
        desc,
        "\n".join([
            page_hero(name, h1, [intro, "No upfront fees. No required vendor changes. No savings, no fee."],
                      crumb_items=[("/", "Home"), ("/industries", "Industries"), (path, name)]),
            checklist("What we review", "Recurring costs we commonly look at.",
                      "Every business is different. These are common starting points.",
                      expenses, band="band-white",
                      note="Not sure where to start? Telecom and internet are often a practical first place to look."),
            steps_block(band="band-ivory"),
            fee_strip(),
            faq(FAQ_CORE),
            cta_band(),
        ]))

# Procurement team audience page (kept at its existing URL)
add("/industries/procurement-manager-icp",
    "For Procurement Teams | SaveStack",
    "SaveStack supports procurement and finance teams with historical pricing data, purchasing power and negotiation capacity. Cincinnati and Northern Kentucky.",
    "\n".join([
        page_hero("For procurement teams", "An extra negotiator on your side of the table.",
                  ["Procurement and finance teams already manage vendors well. SaveStack adds historical pricing data, group purchasing relationships and negotiation capacity, so your team can cover more categories without adding headcount.",
                   "You keep the decisions. We do the research, benchmarking and negotiation."],
                  crumb_items=[("/", "Home"), ("/industries", "Industries"), ("/industries/procurement-manager-icp", "Procurement Teams")]),
        item_list("How we help", "What SaveStack adds to your team.", None,
                  [("Pricing intelligence", "We and our partners maintain proprietary databases of historical pricing to evaluate what you're paying."),
                   ("Purchasing power", "Group purchasing agreements, bulk pricing relationships and vendor partnerships that may not be available to a single business."),
                   ("Negotiation capacity", "We negotiate on your behalf, including within existing contract terms, and categorize every opportunity by effort and impact.")],
                  band="band-white", cols=3),
        steps_block(band="band-ivory"),
        fee_strip(),
        cta_band(),
    ]))

IND_CARDS = [(f"/industries/{s}", n, d.split(". ")[0].replace("SaveStack helps ", "We help ").rstrip(".") + ".") for s, n, d, *_ in IND]
IND_CARDS.append(("/industries/procurement-manager-icp", "Procurement Teams",
                  "Pricing data, purchasing power and negotiation capacity for in-house procurement and finance teams."))

add("/industries",
    "Industries | SaveStack Cost Reduction",
    "SaveStack helps businesses across Cincinnati and Northern Kentucky lower recurring costs: manufacturing, construction, property management, professional services, nonprofits and more.",
    "\n".join([
        page_hero("Industries", "Different industries. The same bills.",
                  ["Most businesses pay for telecom, software, utilities, waste and facility services. The details differ by industry, and so do the opportunities. Here's where we commonly help.",
                   "Don't see your industry? We work with many kinds of businesses with roughly 5 to 200 employees."],
                  crumb_items=[("/", "Home"), ("/industries", "Industries")]),
        card_grid(IND_CARDS, band="band-white"),
        fee_strip(),
        cta_band(),
    ]))

# ================================================================ ABOUT
add("/about",
    "About SaveStack | Cincinnati & Northern Kentucky",
    "SaveStack is a founder-led cost reduction and procurement firm serving businesses in Cincinnati and Northern Kentucky. Meet founder Randolph Scott.",
    "\n".join([
        """<section class="page-hero">
  <div class="container founder">
    <figure class="founder-photo">
      <img src="/assets/img/founder-portrait-alternate-640.webp" srcset="/assets/img/founder-portrait-alternate-640.webp 640w, /assets/img/founder-portrait-alternate-1200.webp 1200w" sizes="(min-width: 900px) 420px, 90vw" width="640" height="640" alt="Randolph Scott, founder of SaveStack" fetchpriority="high" decoding="async">
    </figure>
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">About</li></ol></nav>
      <p class="eyebrow">Local roots. Professional buying power.</p>
      <h1>Every business deserves better buying power.</h1>
      <blockquote>
        <p>Throughout my career, I've helped hundreds of businesses navigate vendor relationships, negotiate contracts and secure better pricing. I've seen that even exceptionally well-run businesses can overpay for the services they use every day, simply because they don't have access to the same pricing information and purchasing resources their vendors do.</p>
        <p>I founded SaveStack to bring that advantage to small and midsize businesses throughout Cincinnati and Northern Kentucky. Our goal is simple: help you keep more of the money your business already earns.</p>
      </blockquote>
      <p class="signature"><strong>Randolph Scott</strong><span>Founder, SaveStack</span></p>
    </div>
  </div>
</section>""",
        """<section class="stats band-forest on-dark" aria-label="Experience behind SaveStack">
  <div class="container">
    <ul class="stats-grid">
      <li class="stat"><span class="num gold">27%</span><span class="label">Historical average savings on renegotiated expenses</span></li>
      <li class="stat"><span class="num">30 years</span><span class="label">Historical pricing intelligence</span></li>
      <li class="stat"><span class="num">100+</span><span class="label">Vendor partnerships established by our founder</span></li>
      <li class="stat"><span class="num">Hundreds</span><span class="label">Businesses helped throughout our founder's career</span></li>
    </ul>
    <p class="fineprint">Figures reflect prior professional experience and available pricing data; results vary. The 27% figure applies to renegotiated expenses, not all operating costs.</p>
  </div>
</section>""",
        item_list("How we work", "What you can expect from SaveStack.", None,
                  [("We start with your vendors", "We prioritize better pricing with the providers you already trust. Vendor changes are never required."),
                   ("You stay in control", "We bring you the options, categorized by effort and impact. Nothing changes without your approval."),
                   ("We do most of the work", "Research, benchmarking and negotiation are on us. Your team provides records and makes the decisions."),
                   ("We're paid when you save", "No upfront fees for our standard engagement. We share 50% of realized recurring savings for three years.")],
                  band="band-white"),
        cta_band(),
    ]))

# ================================================================ CONTACT
add("/contact",
    "Contact SaveStack | Cincinnati & Northern Kentucky",
    f"Talk with SaveStack about lowering your business's recurring costs. Call {PHONE_DISPLAY} or email {EMAIL}. No confidential documents needed to start.",
    f"""<section class="contact contact-page" aria-labelledby="contact-title">
  <figure class="contact-bg">
    <img src="/assets/img/contact-roebling-evening-1280.webp" srcset="/assets/img/contact-roebling-evening-768.webp 768w, /assets/img/contact-roebling-evening-1280.webp 1280w" sizes="100vw" width="1280" height="853" alt="" decoding="async">
  </figure>
  <div class="container">
    <div class="contact-panel">
      <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Contact</li></ol></nav>
      <p class="eyebrow">Let's talk</p>
      <h1 id="contact-title">Let's find out what your business could be saving.</h1>
      <p>Start with a conversation. No confidential documents needed. We'll talk about your business, the bills you pay and where it makes sense to begin.</p>
      <ul class="contact-direct">
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
      {contact_form_html()}
    </div>
  </div>
</section>""")

# ================================================================ LEGAL (DRAFTS: owner must approve)
LEGAL_NOTE = ""  # keep empty in published pages

add("/privacy-policy",
    "Privacy Policy | SaveStack",
    "How SaveStack collects, uses and protects information submitted through savestack.com.",
    "\n".join([
        page_hero("Legal", "Privacy Policy", "Last updated: November 2026", crumb_items=[("/", "Home"), ("/privacy-policy", "Privacy Policy")], cta=False),
        f"""<section class="section band-white">
  <div class="container narrow legal">
    <h2>1. Who we are</h2>
    <p>This Privacy Policy explains how SaveStack ("SaveStack," "we," "us") collects, uses and protects information when you visit savestack.com (the "Site") or contact us through it.</p>
    <h2>2. Information we collect</h2>
    <p><strong>Information you give us.</strong> When you use our contact form, email or call us, we receive the details you choose to share, such as your name, company, email address, phone number and message.</p>
    <p><strong>Information collected automatically.</strong> Like most websites, the Site collects basic technical information such as browser type, device type, pages visited and approximate location derived from your IP address. We use Google Analytics to understand how visitors use the Site. Google Analytics uses cookies; you can learn more at <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites that use its services</a>.</p>
    <p>Please don't send account numbers, bills or other confidential financial information through the contact form. If we work together, we'll agree on confidentiality and a secure way to share records before reviewing them.</p>
    <h2>3. How we use information</h2>
    <ul>
      <li>To respond to your inquiry and communicate with you about our services</li>
      <li>To operate, maintain and improve the Site</li>
      <li>To understand how visitors use the Site</li>
      <li>To comply with legal obligations</li>
    </ul>
    <h2>4. How we share information</h2>
    <p>We do not sell your personal information. We share information only with service providers that help us operate the Site and respond to inquiries (for example, website hosting, form delivery and analytics providers), or when required by law or to protect our rights.</p>
    <h2>5. Security</h2>
    <p>We use reasonable measures to protect information. No method of transmission over the internet or electronic storage is completely secure.</p>
    <h2>6. Third-party links</h2>
    <p>The Site may link to other websites. We are not responsible for their privacy practices or content.</p>
    <h2>7. Your choices</h2>
    <p>You may ask us to access, correct or delete personal information you've provided by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also block or delete cookies in your browser settings.</p>
    <h2>8. Changes to this policy</h2>
    <p>We may update this policy from time to time. The "Last updated" date above shows when it last changed.</p>
    <h2>9. Contact us</h2>
    <p>Questions about this policy? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
  </div>
</section>""",
    ]))

add("/terms-of-use",
    "Terms of Use | SaveStack",
    "Terms that apply to your use of savestack.com.",
    "\n".join([
        page_hero("Legal", "Terms of Use", "Last updated: November 2026", crumb_items=[("/", "Home"), ("/terms-of-use", "Terms of Use")], cta=False),
        f"""<section class="section band-white">
  <div class="container narrow legal">
    <h2>1. Acceptance of terms</h2>
    <p>By accessing or using savestack.com (the "Site"), you agree to these Terms of Use. If you do not agree, please do not use the Site.</p>
    <h2>2. Use of the Site</h2>
    <p>SaveStack grants you a limited, non-exclusive, non-transferable license to access and use the Site for informational purposes. You agree not to misuse the Site, including by attempting to disrupt it, gain unauthorized access, or transmit harmful code.</p>
    <h2>3. Information on the Site</h2>
    <p>Content on the Site is general information about our services. Examples, figures and the profitability calculator are illustrative only and are not a quote, guarantee or promise of results. Actual results vary. The terms of any engagement are set out in a separate written agreement.</p>
    <h2>4. Intellectual property</h2>
    <p>The Site's content, including text, graphics and logos, belongs to SaveStack or its licensors and is protected by intellectual property laws.</p>
    <h2>5. Disclaimers</h2>
    <p>The Site is provided "as is" without warranties of any kind, express or implied. SaveStack does not warrant that the Site will be uninterrupted or error-free.</p>
    <h2>6. Limitation of liability</h2>
    <p>To the fullest extent permitted by law, SaveStack is not liable for damages arising out of or related to your use of the Site.</p>
    <h2>7. Changes to these terms</h2>
    <p>We may update these Terms from time to time. Continued use of the Site after changes are posted means you accept the updated Terms.</p>
    <h2>8. Contact</h2>
    <p>Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>""",
    ]))

add("/suppliers-terms",
    "Information for Vendors & Suppliers | SaveStack",
    "Information for vendors and suppliers interested in working with SaveStack.",
    "\n".join([
        page_hero("Vendors &amp; suppliers", "Information for vendors and suppliers",
                  ["SaveStack works with vendors across telecom, technology, utilities, facility services and other recurring business expenses. Terms for vendor and supplier relationships are set out in individual written agreements.",
                   f"If you're a provider interested in working with SaveStack, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."],
                  crumb_items=[("/", "Home"), ("/suppliers-terms", "Vendors &amp; Suppliers")], cta=False),
    ]))

# ================================================================ LEFTOVER TEMPLATE PAGES (kept at same URLs)
add("/integration",
    "Working With Your Systems | SaveStack",
    "No software to install. SaveStack works from an accounting expense export, your bills and your contracts.",
    "\n".join([
        page_hero("Getting started", "No software to install.",
                  ["SaveStack isn't a software platform. To get started, we work from an accounting expense export (such as QuickBooks), available bills and contracts. We agree on confidentiality and authorization before reviewing any records."],
                  crumb_items=[("/", "Home"), ("/integration", "Getting Started")]),
        steps_block(band="band-white"),
        cta_band(),
    ]))

add("/download",
    "Resources | SaveStack",
    "Resources from SaveStack. Have a question about your business's recurring costs? Talk with us.",
    "\n".join([
        page_hero("Resources", "Looking for something?",
                  ["We don't have downloads available right now. The fastest way to learn what SaveStack can do for your business is a short conversation."],
                  crumb_items=[("/", "Home"), ("/download", "Resources")]),
        card_grid([("/#process", "How it works", "Three steps from a first conversation to lower bills."),
                   ("/solutions", "Solutions", "The recurring expenses we help lower."),
                   ("/#calculator", "Profitability calculator", "See how savings compare with the new sales needed for the same profit.")],
                  band="band-white"),
        cta_band(),
    ]))

add("/changelog",
    "Site Updates | SaveStack",
    "Updates to savestack.com.",
    "\n".join([
        page_hero("Site updates", "What's new on savestack.com",
                  ["November 2026: The site was redesigned to make it easier to understand what SaveStack does, how we're paid and how to get started."],
                  crumb_items=[("/", "Home"), ("/changelog", "Site Updates")]),
        cta_band(),
    ]))
