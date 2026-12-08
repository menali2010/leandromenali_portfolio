#importar bibliotecas
import streamlit as st
import base64
import streamlit.components.v1 as components

@st.cache_data
def carregar_imagem_base64(caminho):
    with open(caminho, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

img_base64 = carregar_imagem_base64("eu.png")
img_bc = carregar_imagem_base64("bc.png")
img_vanzolini = carregar_imagem_base64("vanzolini.png")
img_comerc = carregar_imagem_base64("comerc.png")
img_renova = carregar_imagem_base64("renova.png")
img_pibic = carregar_imagem_base64("pibic.png")
img_anima = carregar_imagem_base64("anima.png")





idioma = st.toggle("🌎 English")

####tab
st.markdown("""
<style>

/* Container */
div[data-baseweb="tab-list"] {
    justify-content: center;
    gap: 0px;
}

/* Botão da tab */
div[data-baseweb="tab-list"] button {
    font-weight: 600 !important;
    padding: 10px 20px;
    color: #ffffff !important;
    background-color: transparent !important;
    border-radius: 8px;
}

/* Texto interno */
div[data-baseweb="tab-list"] button p {
    font-weight: 600 !important;
    color: inherit !important;
}



/* Hover */
div[data-baseweb="tab-list"] button:hover {
    color: #00C2FF !important;
    background-color: rgba(0,194,255,0.08) !important;
}

/* Aba selecionada */
div[data-baseweb="tab-list"] button[aria-selected="true"] {
    color: #00C2FF !important;
    background-color: rgba(0,194,255,0.12) !important;
    border-radius: 8px;
    border-bottom: 3px solid #00C2FF !important;
    box-shadow: none !important;
}

div[data-baseweb="tab-highlight"] {
    background-color: #00C2FF !important;
}

</style>
""", unsafe_allow_html=True)

if idioma:
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "👤 About me", 
    "💼 Professional Experience", 
    "📊 Projects",
    "🧠 Skills", 
    "📫 Contact"
    ])

    with tab1:
        st.set_page_config(page_title="Leandro's Portfolio", page_icon= "💼", layout="centered")
        st.header("About me  \n")
        col1, col2, col3 = st.columns([1,2,1])

        with col2:
            st.markdown(f"""
            <div style="text-align: center;">
                <img src="data:image/png;base64,{img_base64}" style="
                    width:200px;
                    height:200px;
                    border-radius:50%;
                    object-fit:cover;
                    object-position: 00% 20%;
                    border:1px solid #00C2FF;
                    box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                ">
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
        <p style='text-align: justify;'>
        <br>
        My name is Leandro, I am 29 years old, and I hold a degree in Science and Technology (2016–2018) and a degree in Petroleum Engineering (2019–2022) from UNIFESP. I have a strong quantitative background that supports my work with data, from data collection and processing to the generation of strategic insights. Throughout more than five years of professional experience, I have built a career focused on data analysis, market intelligence, and decision support, working across different organizational contexts and addressing complex, multifaceted problems. I am currently pursuing a postgraduate degree in Artificial Intelligence and Data Science.

        <br>
        <p style='text-align: justify;'>
        I currently work as a Senior-Level Market Intelligence Analyst at Ânima Educação, within the Strategy area, where I develop market studies, competitive analyses, portfolio assessments, performance analyses, and studies focused on identifying opportunities and strategic drivers. My work involves transforming data from different sources into information and insights that support decisions related to expansion, brand positioning, performance, and portfolio sustainability. I also contribute to the development of KPIs, reports, and analytical materials to support strategic discussions, while developing the department's portal in Python to centralize information and analytical solutions, increasing the efficiency and accessibility of data.

        <p style='text-align: justify;'>
        My work involves integrating tools and programming languages such as Python, SQL, Excel, Databricks, and VBA to structure, process, and analyze large volumes of data, transforming raw information into clear, reliable, and actionable analyses. I have experience using Power BI to develop dashboards and analytical reports, focusing not only on visualization but also on building narratives that support strategic and operational decision-making. I also use Python for process automation, development of analytical solutions, and creation of applications focused on data accessibility and exploration.

        <p style='text-align: justify;'>
        Throughout my career, I have also worked on organizing and consolidating data from multiple sources — including internal data, open data, consulting information, and operational databases — ensuring consistency, traceability, and analytical quality. In previous roles, I worked with data from the energy and public sectors, developing scenario analyses, KPIs, territorial studies, and solutions to complex problems. In addition, I have been incorporating artificial intelligence into my daily work to optimize analytical processes, accelerate solution development, automate activities, and expand the generation of insights.

        <p style='text-align: justify;'>
        My experience also includes building end-to-end solutions, from identifying and structuring a problem, collecting and processing data, developing the analysis, and creating visualizations to making the information available to end users. This integrated perspective allows me to understand both the technical aspects of a solution and the needs of the people who will use its results to make decisions.

        <p style='text-align: justify;'>
        I work collaboratively with multidisciplinary teams, connecting technical and business areas, always focused on translating complex data into accessible information. My core values are commitment, curiosity, and continuous learning, and I am constantly seeking to strengthen my technical skills and broaden my business perspective. I believe my main differentiator is my ability to combine a strong technical foundation with analytical thinking and strategic vision, using data and technology not only to generate information, but also to support decisions, identify opportunities, and create real business impact.
        </p>
        """, unsafe_allow_html=True)



    with tab2:
        st.markdown("""
            <style>
            /* Caixa do expander */
            div[data-testid="stExpander"] {
                border-radius: 10px;
                border: 1px solid rgba(0,194,255,0.2);
                background-color: rgba(0,194,255,0.03);
                transition: all 0.3s ease;
                margin-bottom: 10px;
                overflow: hidden;
            }

            /* Hover */
            div[data-testid="stExpander"]:hover {
                background-color: rgba(0,194,255,0.06);
                transform: translateY(-2px);
            }

            /* Quando aberto (ajuste correto) */
            div[data-testid="stExpander"] details[open] {
                border: 1px solid #00C2FF;
                background-color: rgba(0,194,255,0.02);
            }

            div[data-testid="stExpander"] summary * {
                font-weight: 700 !important;
                font-size: 16px !important;
            }
            </style>
        """, unsafe_allow_html=True)
        
        st.header("Professional Experience")

        with st.expander("Ânima Educação (2024-Present)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_anima}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 50% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)

            st.markdown("""
            <br>
            <p style='text-align: justify;'>
            Currently, I work as a Market Intelligence Analyst at Ânima Educação, within the Strategy team, focusing on data analysis, market intelligence, and decision-making support. My role involves transforming data from different sources into information and insights to support strategic studies, portfolio analysis, performance evaluation, opportunity identification, and business decision-making.

            <p style='text-align: justify;'>
            I work with portfolio analyses and market studies, performing data cross-referencing, comparative analyses, KPI evaluation, trend analysis, and competitive scenario assessments. I use data to identify opportunities, understand market behaviors, and support discussions related to business expansion, brand positioning, and portfolio sustainability.

            <p style='text-align: justify;'>
            I also contribute to the development and continuous improvement of the team's internal portal using Python, designing solutions to centralize information, automate processes, and facilitate access to studies and KPIs. In this context, I work with Python, Databricks, and Excel for data processing, consolidation, analysis, and delivery, aiming to increase the efficiency and reliability of analytical processes.

            <p style='text-align: justify;'>
            My work combines quantitative analysis, business acumen, and solution development, with a focus on transforming complex data into clear and actionable insights. I also contribute to the development of KPIs, reports, and executive materials, helping different teams and leadership access reliable information to support strategic decisions.

            <p style='text-align: justify;'>
            This experience has strengthened my ability to connect technology, data, and strategy, working across the entire analytical process—from data structuring and exploration to result interpretation and the generation of business recommendations.

            </p>
            """, unsafe_allow_html=True)



        with st.expander("Grupo BC Energia (2024-2026)"):
            
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_bc}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 00% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            st.markdown("""
            <p style='text-align: justify;'>
            <br>
            I worked in the Middle Office area with a strong focus on data analysis applied to the energy market, providing direct support for price formation and strategic decision-making. My role involved collecting, processing, and consolidating data from multiple sources — including energy, electrical, hydrological, open data, and consulting firm information — ensuring consistency, traceability, and quality of the datasets used in analyses.

            <p style='text-align: justify;'>
            I was responsible for structuring and maintaining historical databases used in PLD forecasting studies, organizing relevant variables and enabling comparative analyses between current scenarios and past periods with similar characteristics. This work required not only technical data processing but also critical analysis to identify patterns, outliers, and potential inconsistencies that could impact the projections.

            <p style='text-align: justify;'>
            I developed diagnostic and forecasting reports focused on interpreting electro-energetic and hydrometeorological conditions, assessing their impact on price behavior, and directly supporting areas such as trading, pricing, and market intelligence. These analyses were used both internally and as support in interactions with clients and stakeholders.
            
            <p style='text-align: justify;'>
            I also worked on creating interactive dashboards in Power BI, designing visualizations focused on monitoring key indicators and price scenarios. The dashboards were built with an emphasis on clarity, usability, and decision support, enabling quick analyses and comparisons across different variables and time horizons.
            
            <p style='text-align: justify;'>
            In addition, I developed automations in Python for data collection, processing, and storage, including API integration and the execution of SQL queries (via SQLite) within the code itself. This significantly reduced manual effort, increased the frequency of database updates, and improved the reliability of the analyses.

            <p style='text-align: justify;'>
            I actively participated in technical meetings with institutions in the electricity sector and in internal discussions, acting as a bridge between data and business by translating complex information into clear and actionable insights. I also contributed to organizing model execution routines, standardizing analytical processes, and promoting best practices in data usage.                        
            </p>
            
                        
            """, unsafe_allow_html=True)

            if "img_index" not in st.session_state:
                st.session_state.img_index = 0

            imagens = [
            "BIs/Carga1H.png",
            "BIs/Carga2H.png",
            "BIs/Carga1F.png",
            "BIs/Carga2F.png",
            "BIs/Carga3F.png",
            "BIs/Carga4F.png",
            "BIs/EARM1H.png",
            "BIs/EARM2H.png",
            "BIs/EARM3H.png",
            "BIs/EARM4H.png",
            "BIs/ENA1H.png",
            "BIs/ENA2H.png",
            "BIs/ENA3H.png",
            "BIs/ENA1F.png",
            "BIs/ENA2F.png",
            "BIs/ENA3F.png",
            "BIs/Hidrologia1.png",
            "BIs/PLD1H.png",
            "BIs/PLD2H.png",
            "BIs/Precip1F.png",
            "BIs/Precip1H.png",
            "BIs/Precip2H.png",
            "BIs/RodadaPreco1.png",
            ]
            

            st.markdown("<p style='text-align: center;'> <u><b>Developed dashboards</b></u>", unsafe_allow_html=True)
            col1, col2, col3 = st.columns([1,18,1])

            with col1:
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                if st.button("◀"):
                    st.session_state.img_index = (st.session_state.img_index - 1) % len(imagens)

            with col2:
                st.image(imagens[st.session_state.img_index], use_container_width=True)

            with col3:
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                if st.button("▶"):
                    st.session_state.img_index = (st.session_state.img_index + 1) % len(imagens)

        with st.expander("Fundação Vanzolini (2024-2026)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_vanzolini}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 50% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            st.markdown("""
            <p style='text-align: justify;'>
        
            <p style='text-align: justify;'>          
            I worked as an analyst and, at certain periods, as a coordinator on projects focused on the public sector and strategic institutions, such as SABESP, PRODESP, municipal governments, and port operations (CODEBA), with a focus on applying data analysis to support management and decision-making. My role involved both technical execution and team coordination, assigning tasks, monitoring deliverables, and ensuring the quality and alignment of results with project objectives.

            <p style='text-align: justify;'>
            From a technical standpoint, I used Python for data collection, processing, organization, and analysis from various sources, structuring consistent datasets for studies and reports. In specific projects, I also worked with geolocation and spatial analysis, using Python libraries and tools such as QGIS for handling geographic data, generating maps, and supporting territorial analyses, contributing to studies with a relevant spatial dimension.

            <p style='text-align: justify;'>
            In addition, I participated in the development of solutions that incorporated artificial intelligence to support analysis and automate operational steps, with the goal of increasing process efficiency, reducing execution time, and standardizing analytical deliverables. These initiatives contributed to improving team productivity and the consistency of delivered results.
            
            <p style='text-align: justify;'>
            I also played an active role in the preparation of technical documents, specialized reports, and institutional materials, translating complex analyses into clear and well-structured content for different audiences. In parallel, I worked on the development of courses and educational materials, contributing to the technical training of professionals and the dissemination of knowledge in public and organizational contexts.
            
            <p style='text-align: justify;'>
            This experience combined analytical work, team coordination, and the production of technical content, always with a focus on generating value through the structured use of data, process standardization, and the continuous improvement of deliverables.                        
            </p>
            
                        
            """, unsafe_allow_html=True)

        with st.expander("Comerc Energia (2021-2022)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_comerc}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 00% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("""
            <br>       
            <p style='text-align: justify;'>          
            I worked in the Generator Management area, focusing on the analysis and interpretation of operational and regulatory data from power generation assets. My responsibilities included monitoring asset performance, organizing and consolidating technical information, and preparing specialized reports aimed at both internal support and client service, as well as supporting regulatory advisory activities.

            <p style='text-align: justify;'>
            On a daily basis, I worked with data related to asset operation and performance, structuring analyses that enabled the evaluation of efficiency indicators, regulatory compliance, and operational conditions. These analyses were used as a basis for decision-making support, contributing to greater clarity regarding asset performance and the identification of improvement opportunities.

            <p style='text-align: justify;'>
            I actively participated in cross-functional interactions, promoting integration between technical, regulatory, and commercial teams, especially in discussions related to energy commercialization strategies. In this context, the use of data was essential to support decisions and align expectations across teams, ensuring greater consistency in the strategies adopted.
            
            <p style='text-align: justify;'>
            I also worked on optimizing internal processes through the implementation of automations using VBA and Python, reducing manual activities, standardizing operational routines, and increasing the reliability of deliverables. These automations contributed to significant efficiency gains, allowing greater focus on strategic analysis and less effort on repetitive tasks.
            
            <p style='text-align: justify;'>
            Overall, my role combined data analysis, regulatory support, process automation, and business interface, always focusing on information quality, operational efficiency, and decision-making support.                        
            </p>
            
                        
            """, unsafe_allow_html=True)
        
        with st.expander("Renova Consultoria (2021)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_renova}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 00% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
        
            <p style='text-align: justify;'>          
            Temporary work focused on automating processes and calculations within a biomass power plant system, with an emphasis on standardization and agility in handling operational spreadsheets. I worked on developing solutions in VBA (Visual Basic for Applications) to automate repetitive routines, structure calculations, and reduce manual intervention, contributing to greater consistency and reliability of the information used in analyses and internal controls.
            </p>
            
                        
            """, unsafe_allow_html=True)

        with st.expander("PIBIC - CNPQ (2018-2021)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_pibic}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 50% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            st.markdown("""
            <p style='text-align: justify;'>
    
            <p style='text-align: justify;'>          
            Research project focused on applying data analysis and Machine Learning techniques to model environmental variables, with an emphasis on solar irradiation prediction. In the initial phase, I participated in the development of Artificial Neural Networks, working from data collection and organization to preprocessing, variable selection, model training, and performance evaluation. This phase involved experimenting with different architectures and parameters to understand model behavior and generalization capacity.

            <p style='text-align: justify;'>
            Throughout the project, I used Python as the main tool, building data pipelines for processing, cleaning, and preparing datasets, as well as implementing Machine Learning models. Later, I advanced to using established libraries such as scikit-learn, which enabled more efficient development, greater focus on result validation, and comparison across different modeling approaches, while maintaining attention to data quality and prediction consistency.

            <p style='text-align: justify;'>
            In addition to modeling, I contributed to the critical analysis of results, evaluating performance metrics and identifying model limitations in the face of natural variations in environmental data, such as seasonality and atypical weather conditions. This stage was essential for properly interpreting results within context.
            
            <p style='text-align: justify;'>
            In a complementary project, I used the PVSyst tool to conduct an energy efficiency study and assess the solar power generation potential of buildings at UNIFESP, Santos campus. The work involved simulating photovoltaic generation scenarios, considering variables such as solar irradiation, system characteristics, and local conditions. Based on this, comparative analyses were developed to evaluate energy performance and solar utilization potential, contributing to the understanding of technical feasibility and supporting decision-making in an institutional context.
            
            <p style='text-align: justify;'>
            Overall, the experience integrated concepts from data science, statistical modeling, energy simulation, and scenario analysis, strengthening my ability to work with complex data, structure analyses, and extract relevant insights across different contexts.                        
            </p>
            
                        
            """, unsafe_allow_html=True)

    with tab3:
        with st.expander("Market Intelligence Portal - Portfolio Insights"):
            st.markdown("<p style='text-align: center;'> <u><b>Portfolio Insights - Market Intelligence Portal</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Portfolio Insights is an internal Market Intelligence portal developed to centralize data, analyses, and processes related to academic portfolio management, transforming information distributed across different sources and operational activities into a single, structured, and decision-oriented experience. The solution was developed with the goal of reducing manual processes, centralizing information, and providing greater agility, standardization, and reliability to the activities performed by teams.
            <p style='text-align: justify;'>
            The project emerged from the need to transform processes that previously relied on queries, spreadsheets, manual data manipulation, and multiple information sources into structured and integrated digital workflows. The portal allows users to work with large volumes of data, apply filters, visualize indicators and analyses, interact with tables, enter information directly through the application, and work with Excel files while keeping information centralized in a structured database.
            <p style='text-align: justify;'>
            More than just a dashboard, Portfolio Insights was designed as a business support tool, connecting data, business rules, analyses, and operational processes within a single application. The solution brings data analysis closer to users' daily workflows, allowing different stages of the process to be performed directly within the portal and reducing the need to switch between different tools and information sources.
            <p style='text-align: justify;'>
            From a functional perspective, the application supports different dimensions of the academic portfolio, providing tools for data querying, filtering, and analysis. Developed features include interactive tables, filters based on different attributes, data editing, input validation, Excel file upload and download, and mechanisms for tracking changes. This structure provides users with greater autonomy while allowing information to be handled in a more organized and standardized manner.
            <p style='text-align: justify;'>            
            On the data side, the application uses Python and Pandas for data processing, transformation, organization, and validation, while Databricks is used as the environment for querying, processing, and persisting data. SQL integration enables structured queries and the processing of large volumes of information. Excel remains integrated into the workflow as a complementary mechanism for data input and updates, allowing files to be uploaded, processed, and made available for download when necessary.
            <p style='text-align: justify;'>            
            The application was also designed to provide a user experience closer to that of a traditional web system. HTML, CSS, and Bootstrap Icons were used to customize visual elements and interface components beyond the standard capabilities of Streamlit. Interactive components, editable tables, filters, buttons, indicators, and different navigation flows were developed to create an interface better suited to users' daily workflows and the specific needs of the business.
            <p style='text-align: justify;'>            
            Another important aspect of the project is automation and the reduction of manual activities. The portal incorporates structural validations, data processing, business rule implementation, and input controls, reducing steps that previously had to be performed manually through spreadsheets or independent queries. The system was also structured to identify actual changes before persisting information, avoiding unnecessary database updates and making the data persistence process more controlled and efficient.
            <p style='text-align: justify;'>            
            The solution's architecture combines different areas of application development and data analysis, involving data engineering, application development, data processing and analysis, process automation, and data visualization. This integration allows the portal not only to present indicators but also to directly participate in the processes that generate and modify the data used by the teams.
            <p style='text-align: justify;'>            
            As a result, Portfolio Insights provides a more centralized, standardized, traceable, and efficient structure for managing academic portfolio information. The reduction of manual data manipulation, integration with Databricks, use of Excel as a complementary mechanism, and ability to execute different stages directly within the application contribute to faster and more organized processes, while facilitating access to the information required for analysis and strategic decision-making.
            
            </p>            
                
            """, unsafe_allow_html=True)
            st.video("BIs/portfolioinsight.mp4")


        with st.expander("Pizzeria Management System"):
            st.markdown("<p style='text-align: center;'> <u><b>Pizzeria Operations & Financial Control Dashboard</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            The project consists of a complete operational and financial management system developed for a traditional pizzeria with over two decades of activity, aiming to modernize and centralize all ordering, service, and cash control processes. The solution was designed to replace manual workflows with an integrated digital system, increasing operational efficiency, reducing human errors, and providing a real-time analytical view of the business.
            
            <p style='text-align: justify;'>
            From a functional perspective, the system covers the entire pizzeria operation, including all main sales channels: delivery, pickup, dine-in, and all-you-can-eat service (rodízio). In the delivery module, the system organizes orders by payment type and fulfillment method, allowing revenue tracking separated into cash, PIX (instant payment), and card transactions, as well as distinguishing between delivery and pickup orders. This enables a more precise analysis of profitability per channel and improves the management of operational delivery costs.
            
            <p style='text-align: justify;'>
            In the dine-in module, the system provides complete table and in-house consumption management, recording orders in a structured way and automatically separating revenue by payment method. This ensures better organization of in-person service and simplifies cash closing and order reconciliation. In the rodízio module, the system automatically tracks customers by category (adults and children), applying equivalence rules for consumption calculation and generating specific revenue metrics for this service model, which is a key part of the business.
            
            <p style='text-align: justify;'>
            Additionally, the system integrates pickup order management, allowing full tracking of counter pickup sales with separated revenue and payment methods. This complete segmentation of sales channels provides a detailed operational overview, enabling the identification of the most profitable service models and those that require operational improvements.
            
            <p style='text-align: justify;'>
            On the financial side, the system consolidates all data into an interactive dashboard built with a modern graphical interface, enabling the visualization of key metrics such as total revenue, revenue by payment method, number of orders per category, and operational costs such as estimated delivery expenses. The dashboard also supports date-range filtering, allowing historical analysis and performance comparison over time.
            
            <p style='text-align: justify;'>
            One of the key highlights of the project is the cash closing module, which automates daily financial reconciliation. In this module, it is possible to view consolidated revenue and dynamically register operational expenses with multiple categories and responsible parties. The system automatically calculates total expenses and final cash balance, and also enables detailed report generation and thermal printer output, facilitating physical reconciliation and administrative control.
            
            <p style='text-align: justify;'>
            From a technical standpoint, the system was developed in Python using PySide6 for the graphical interface, extensively leveraging components such as QMainWindow, QDialog, QScrollArea, QGridLayout, and QFrame to build a modern and responsive UI. Data persistence is handled through JSON files, ensuring simplicity and flexibility in storing operational data. The project also uses date manipulation, state control, and structured business logic to properly separate sales flows. For printing, the QPrinter library was used, enabling integration with thermal printers commonly used in commercial environments.
            
            <p style='text-align: justify;'>
            As a result, the system delivered significant operational gains for the business, including greater control over all sales channels, reduced human errors in cash closing, automation of financial and operational processes, and a much clearer and more strategic view of the business. The integration of delivery, dine-in, pickup, and rodízio into a single platform enables centralized, efficient, and scalable management, raising the overall level of operational professionalism.
            
            </p>
            """, unsafe_allow_html=True)

            st.video("BIs/Pizzaria.mp4")
            
        with st.expander("HR Dashboard"):
            st.markdown("<p style='text-align: center;'> <u><b>Human Resources Dashboard</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            This project consists of the development of an interactive Human Resources dashboard in Power BI, built using fictitious data, with the objective of demonstrating not only technical proficiency in data analysis but also the ability to design analytical solutions focused on user experience and storytelling.
            
            <p style='text-align: justify;'>
            The dashboard was structured to provide a comprehensive and integrated view of the workforce, including key indicators such as headcount, hires, terminations, turnover, average age, and gender distribution. The data modeling followed best practices, using DAX to create dynamic and intelligent measures capable of automatically responding to applied filters, ensuring consistency and reliability in the analysis.
            
            <p style='text-align: justify;'>
            One of the key differentiators of this project is the advanced use of DAX for comparative and cumulative calculations, such as year-over-year (YoY) analysis, as well as the creation of custom metrics tailored to the Human Resources context. These measures enable a more strategic interpretation of the data, going beyond simple visualization and supporting deeper insights into organizational behavior over time.
            
            <p style='text-align: justify;'>
            From a visual perspective, the dashboard was carefully designed to resemble modern digital product interfaces. HTML and CSS elements were incorporated within Power BI to create customized components such as interactive cards, indicators with percentage variation, hover effects, and dynamic visual elements. This approach significantly enhanced the visual quality of the dashboard, bringing it closer to solutions used in more sophisticated corporate environments.
            
            <p style='text-align: justify;'>            
            User experience was a priority throughout the development process. The layout was organized to facilitate readability and navigation, with clear visual hierarchy, consistent use of colors and spacing, and intuitive interactions through segmented filters. Users can explore the data by department, time period, and other relevant dimensions, with immediate responses across all visuals.
            
            <p style='text-align: justify;'>            
            The dashboard also incorporates different types of visualizations to support multiple analytical objectives, including bar charts, funnel charts, donut charts, and geographic maps. The use of maps enables the visualization of employee distribution by location, adding a spatial dimension to the analysis. Additionally, performance, recruitment, and satisfaction charts provide insights into workforce quality, talent acquisition efficiency, and organizational climate.
            
            <p style='text-align: justify;'>            
            Another important aspect is the focus on visual consistency and identity, using design patterns such as rounded corners, subtle shadows, and microinteractions, which contribute to a more professional and polished interface. This attention to detail demonstrates not only technical skills but also sensitivity to design and usability, which are increasingly valued in the data field.
            
            <p style='text-align: justify;'>            
            Overall, this project highlights the ability to transform data into strategic information through a solid combination of modeling, analysis, and design. More than a technical exercise, the dashboard was developed with a product-oriented mindset, aiming to deliver real value to end users through clarity, interactivity, and refined aesthetics.                    
                                                    
            </p>            
                
            """, unsafe_allow_html=True)
            st.video("BIs/HR1.mp4")

        with st.expander("Energy Consumption Dashboards"):
            st.markdown("<p style='text-align: center;'> <u><b>Net Load Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for net load forecast analysis, focusing on daily and hourly variations across different models and run dates.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate variations, compare models, and perform temporal analysis. Data processing techniques, dynamic filters, and segmentations were applied, enabling interactive and flexible navigation.
            <p style='text-align: justify;'>
            The objective of the dashboard is to compare forecast scenarios, identify differences between models, and analyze load behavior over time, supporting decision-making and the interpretation of system variations.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Gross Load and Temperature Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for gross load analysis with a focus on correlation with temperature, allowing the evaluation of hourly and daily variations across different models and run dates.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate variations, compare scenarios, and integrate climate variables. Data organization techniques, dynamic filters, and segmentations were applied, enabling an interactive and exploratory analysis.
            <p style='text-align: justify;'>
            The objective of the dashboard is to identify patterns and relationships between load and temperature, evaluating possible correlations and supporting the interpretation of the impact of climate factors on energy consumption.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida2.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Weekly Load Forecast Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for monitoring weekly load forecasts, enabling continuous comparison between forecasted and actual values throughout the operational week.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate variations, consolidate indicators, and analyze adherence between models (DECOMP) and actual data (IPDO). Dynamic updating techniques, historical comparisons, and interactive filters were applied to support data exploration.
            <p style='text-align: justify;'>
            The objective of the dashboard is to monitor the daily evolution of forecasts, evaluate deviations (delta) between forecasted and actual values, and analyze model accuracy over time, supporting decision-making and operational monitoring.           
            </p>                           
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida3.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Structural Load Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for structural load forecast analysis, integrating different temporal views and comparisons between historical data and future projections.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators, analyze variations, and compare scenarios. Multiple data sources were integrated, including PEN projections, DECOMP revisions, and macroeconomic indicators such as GDP (Focus), along with the application of dynamic filters and segmentations for interactive exploration.
            <p style='text-align: justify;'>
            The objective of the dashboard is to monitor the evolution of load projections, evaluate revisions over time, and analyze consistency across different scenarios, supporting the interpretation of the structural behavior of energy demand.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida4.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Load Historical Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for analyzing energy load behavior, focusing on the distribution across subsystems and the temporal evolution of consumption.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate daily and monthly indicators, as well as enabling comparisons across periods and different regions of the system. Data structuring techniques, dynamic filters, and interactivity through tooltips were applied, allowing for intuitive and exploratory navigation.
            <p style='text-align: justify;'>
            The objective of the dashboard is to provide a clear and accessible view of energy consumption, enabling the identification of patterns, trends, and the representativeness of each subsystem, supporting comparative analysis and the interpretation of the behavior of the National Interconnected System over time.
            </p>          
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida5.mp4")



        with st.expander("EARM Dashboards (Energy Storage)"):
            st.markdown("<p style='text-align: center;'> <u><b>EARM Historical Dashboard</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed to monitor energy storage levels (EARM), enabling daily and monthly historical analysis by subsystem.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators, perform temporal comparisons, and analyze seasonality. Dynamic filters for period, subsystem, and type of metric (percentage or MWm) were applied, enabling interactive and flexible navigation.
            <p style='text-align: justify;'>
            The objective of the dashboard is to monitor reservoir behavior over time, compare levels across different periods, and support the analysis of the system’s energy availability.
            </p>                     
                 
            """, unsafe_allow_html=True)
            st.video("BIs/EARM1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Daily EARM Monitoring Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed to monitor variations in reservoir levels (EARM) by subsystem, focusing on quick and objective comparisons.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate daily variations in MWm and percentage. Visual organization techniques and graphical indicators were applied to facilitate data interpretation.
            <p style='text-align: justify;'>
            The objective of the dashboard is to enable agile analysis of increases or decreases in reservoir levels, supporting operational monitoring and decision-making.
                        
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/EARM2H.png")

            st.markdown("<p style='text-align: center;'> <u><b>EARM Monitoring by Reservoir Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for detailed analysis of EARM by reservoir, enabling exploration by basin, subsystem, and different time granularities.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators, perform temporal comparisons, and calculate the representativeness of reservoirs within each subsystem. Chained dynamic filters (basin, reservoir, and subsystem) were applied, along with visualization options in MWm and percentage.
            <p style='text-align: justify;'>
            The objective of the dashboard is to deepen the analysis of reservoir behavior, allowing the identification of patterns, comparison across periods, and evaluation of each asset’s contribution to the total system storage.           

            </p>         
                            
            """, unsafe_allow_html=True)
            st.video("BIs/EARM2.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>EARM Monitoring by Basin Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for EARM analysis by basin within the National Interconnected System, enabling daily, monthly, and period-over-period comparisons.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators and perform temporal comparisons. Dynamic filters for period and metric type (MWm and percentage) were applied, enabling interactive and flexible navigation.
            <p style='text-align: justify;'>
            The objective of the dashboard is to analyze basin behavior over time, identify patterns, and support the interpretation of the evolution of energy storage within the system.
            </p>        
                 
            """, unsafe_allow_html=True)
            st.video("BIs/EARM3.mp4")



        with st.expander("ENA Dashboards (Natural Inflow Energy)"):
            st.markdown("<p style='text-align: center;'> <u><b>ENA Historical Dashboard</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for ENA analysis of the National Interconnected System, focusing on comparisons across periods and its relationship with the Long-Term Average (LTA).
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators, perform calculations relative to the LTA, and compare subsystems. Dynamic filters for period and metric type (MWm and percentage of LTA) were applied, along with complementary visualizations to analyze each subsystem’s contribution to the SIN.
            <p style='text-align: justify;'>
            The objective of the dashboard is to monitor ENA behavior over time, identify deviations from the LTA, and analyze the contribution of each subsystem within the context of the electrical system.
            </p>      
                 
            """, unsafe_allow_html=True)
            st.video("BIs/ENA1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Daily ENA Monitoring Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed to monitor the daily variation of ENA by subsystem, focusing on comparison with the previous day.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate daily variations. Period filters and complementary visual resources, such as bar charts, were applied to facilitate interpretation.
            <p style='text-align: justify;'>
            The objective of the dashboard is to enable quick analysis of ENA fluctuations, supporting operational monitoring and the identification of relevant variations in the system.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA2H.png")


            st.markdown("<p style='text-align: center;'> <u><b>ENA by Basin Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed to monitor ENA by basin, enabling daily and monthly analysis over time.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators and perform temporal comparisons. Dynamic filters for period and metric type (MWm and percentage) were applied, along with integration of geographic visualization for basin location.
            <p style='text-align: justify;'>
            The objective of the dashboard is to analyze ENA behavior by region, compare periods, and support the interpretation of hydrological evolution in the system. The objective of the dashboard is to monitor ENA behavior over time, identify deviations from the LTA, and analyze the contribution of each subsystem within the context of the electrical system.
            </p>           
                 
            """, unsafe_allow_html=True)
            st.video("BIs/ENA2.mp4")


            st.markdown("<p style='text-align: center;'> <u><b>Daily ENA Forecast Monitoring Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for analyzing future ENA expectations, based on different models and weekly revisions.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators and compare scenarios. Dynamic filters by model and period were applied, allowing the analysis of forecast evolution over recent days.
            <p style='text-align: justify;'>
            The objective of the dashboard is to compare ENA projections across models and revisions, enabling the evaluation of trends and recent variations in the system’s hydrological expectations.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA1F.png")


            st.markdown("<p style='text-align: center;'> <u><b>Comparative ENA Forecast Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for analyzing the future behavior of ENA by subsystem, on both daily and monthly bases.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to compare forecast models and different publication periods. Dynamic filters were applied, allowing switching between granularities and scenarios.
            <p style='text-align: justify;'>
            The objective of the dashboard is to compare ENA projections, evaluate variations between models, and analyze the evolution of hydrological expectations over time.
            </p>             
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA2F.png")


            st.markdown("<p style='text-align: center;'> <u><b>Comparative ENA Forecast Dashboard by Model and Period</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for comparative analysis of ENA forecasts across models, focusing on daily and monthly values by subsystem.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate variations between models, compare with the LTA, and consolidate monthly indicators. Dynamic filters by run date and subsystem were applied, enabling interactive and detailed analysis.
            <p style='text-align: justify;'>
            The objective of the dashboard is to compare forecasts across models, evaluate daily and monthly differences, and analyze ENA positioning relative to the historical average, supporting the interpretation of hydrological expectations.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA3F.png")
        

        with st.expander("PLD Dashboards"):
            st.markdown("<p style='text-align: center;'> <u><b>PLD Historical Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for energy price analysis (PLD and CMO), focusing on daily monitoring and monthly comparisons by subsystem.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate indicators and compare variables across periods. Dynamic filters for period and subsystem were applied, enabling interactive and flexible navigation.
            <p style='text-align: justify;'>
            The objective of the dashboard is to monitor the difference between PLD and CMO, analyze their evolution over time, and support the interpretation of price behavior in the electrical system.
            </p>           
                 
            """, unsafe_allow_html=True)
            st.video("BIs/PLD1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>PLD Monitoring Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed to monitor PLD and CMO, focusing on daily and monthly analysis by subsystem.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to consolidate averages, compare variables, and analyze different granularities. Dynamic period filters were applied, allowing switching between monthly views and detailed daily breakdowns.
            <p style='text-align: justify;'>
            The objective of the dashboard is to monitor PLD behavior throughout the month, compare it with CMO on a monthly basis, and support more detailed analyses in specific periods.
            </p>           
                 
            """, unsafe_allow_html=True)
            st.video("BIs/PLD2.mp4")
        

        with st.expander("Precipitation Dashboards"):
            st.markdown("<p style='text-align: center;'> <u><b>Precipitation Forecast Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for precipitation analysis, focusing on comparisons between models and variations across periods and regions.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate differences between models and consolidate indicators. Dynamic filters by subsystem, period, models, and run dates were applied, along with the integration of geospatial data to associate basins and regions.
            <p style='text-align: justify;'>
            The objective of the dashboard is to compare precipitation forecasts across models, analyze variations over time, and support the interpretation of hydrological scenarios.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/Precip1F.png")

            st.markdown("<p style='text-align: center;'> <u><b>Precipitation Monitoring Dashboard</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard developed for analyzing observed rainfall, focusing on accumulated values by basin and comparison with forecasts from different models.
            <p style='text-align: justify;'>
            The solution was built in Power BI, using data modeling and DAX measures to calculate accumulations and compare observed versus forecasted values. Period filters and data organization by basin were applied, enabling a clear and objective analysis.
            <p style='text-align: justify;'>
            The objective of the dashboard is to compare observed precipitation with forecasts, evaluate model adherence, and support the interpretation of hydrological scenarios.
            </p>           
                 
            """, unsafe_allow_html=True)
            st.image("BIs/Precip1H.png")        

    with tab4:
        #st.header("Habilidades")
        col1, col2, col3 = st.columns([1,1,1])
        with col2:
            html_code = """
            <div style="
                display: flex;
                justify-content: center;
                align-items: center;
                height: 300px;
                width: 100%;
            ">
            <div id="tagcloud" style="width: 100%; height: 300px;"></div>

            <style>
            #tagcloud span {
                color: #00C2FF !important; /* cor gelo */
                font-weight: bold;
                font-size: 14px;
            }
            </style>

            <script src="https://cdn.jsdelivr.net/npm/TagCloud@2.2.0/dist/TagCloud.min.js"></script>

            <script>
            const container = '#tagcloud';
            const texts = [
                'Python','SQL','Power BI','VBA','ETL','Modeling','APIs','Microsoft Office','Automation',
                'Data','Storytelling', 'AI', 'Databricks',
                'Comunication','Team Work','Problem Solving'
            ];

            TagCloud(container, texts, {
                radius: 110,
                maxSpeed: 'fast',
                initSpeed: 'normal',
                direction: 135,
                keep: true
            });
            </script>
            """

            components.html(html_code, height=200)

        st.subheader("Languages")
            
        st.write("- Portuguese")
        st.progress(1.0)
        st.write("- English")
        st.progress(0.8)
        st.markdown("""
        <p style='text-align: justify;'>
    
        <br>
        </p>
        """, unsafe_allow_html=True)

        
        st.subheader("Programming Languages & Tools")

        col1, col2, col3, col4= st.columns(4)

        with col1:
            st.write("- Python")
            st.write("- SQL")

        with col2:
            st.write("- VBA")
            st.write("- Pacote Office")
        
        with col3:
            st.write("- Power BI")
            st.write("- Tableau")

        with col4:
            st.write("- Databricks")
            st.write("- HTML/CSS")


        st.subheader("AI Applied to Data")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- AI Agents")
        with col2:
            st.write("- Process Automation")

        st.subheader("BI & Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- Data Analysis")
            st.write("- Data Visualization")
            st.write("- Definition of Metrics and KPIs")

        with col2:
            st.write("- Data Storytelling")
            st.write("- KPI Monitoring & Tracking")
            st.write("- Identification of Business Insights")

        st.subheader("Data Engineering & Processing")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- ETL")
            st.write("- Data Modeling")
            

        with col2:
            st.write("- APIs")
            st.write("- Process Automation")
            


        st.subheader("Soft Skills")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- Teamwork")   
            st.write("- Critical Thinking")
            st.write("- Clear Communication")
            st.write("- Proactivity")
            st.write("- Autonomy")

        with col2:
            st.write("- Business-Oriented Thinking")
            st.write("- Problem Solving")
            st.write("- Analytical Thinking")
            st.write("- Attention to Detail")
            st.write("- Adaptability")
        

            
            


        

        
    with tab5:
        st.header("Contact")
        st.markdown("""
        <p style='text-align: justify;'>
        Available for opportunities in the areas of data analysis, business intelligence, and data engineering, with a focus on transforming data into strategic decisions. Feel free to get in touch for opportunities, collaborations, or discussions about data and technology. I am currently seeking remote work opportunities, but I am also available to travel when necessary for meetings or in-person engagements.
        </p>
        """, unsafe_allow_html=True)
        st.subheader("Direct Contact")
        st.write("📧 Email: leandro_menali@hotmail.com")
        st.write("🔗 LinkedIn: https://www.linkedin.com/in/leandro-menali-ferreira-463355165/")
        st.write("📱 Phone: (35) 99124-3069")
        st.write("📍 Location: Passos, Minas Gerais, Brazil")






else:
    st.set_page_config(page_title="Portfolio do Leandro",  page_icon= "💼", layout="centered")
    st.markdown("""
    <style>
    div[data-baseweb="tab"] {
        min-width: 350px !important;
        padding: 6px 10px !important;
    }
    </style>
    """, unsafe_allow_html=True)
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👤 Sobre mim", 
        "💼 Experiências Profissionais", 
        "📊 Projetos",
        "🧠 Habilidades", 
        "📫 Contato"
    ])

    with tab1:
        st.header("Sobre mim  \n")
        col1, col2, col3 = st.columns([1,2,1])

        with col2:
            st.markdown(f"""
            <div style="text-align: center;">
                <img src="data:image/png;base64,{img_base64}" style="
                    width:200px;
                    height:200px;
                    border-radius:50%;
                    object-fit:cover;
                    object-position: 00% 20%;
                    border:1px solid #00C2FF;
                    box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                ">
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
        <p style='text-align: justify;'>
        <br>
        Me chamo Leandro, tenho 29 anos, sou formado em Ciência e Tecnologia (2016-2018) e Engenharia de Petróleo (2019-2022) pela UNIFESP, com uma base quantitativa sólida que sustenta minha atuação em dados, desde a coleta e tratamento até a geração de insights estratégicos. Ao longo de mais de cinco anos de experiência profissional, construí uma trajetória voltada à análise de dados, inteligência de mercado e suporte à tomada de decisão, atuando em diferentes contextos organizacionais e lidando com problemas complexos e multifatoriais. Atualmente estou cursando Pós Graduação em Inteligência Artificial e Ciência de Dados.

        <br>
        <p style='text-align: justify;'>
        Atualmente, atuo como Analista de Inteligência de Mercado Senior na Ânima Educação, na área de Estratégia, onde desenvolvo estudos de mercado, análises competitivas, avaliações de portfólio, análises de performance e estudos voltados à identificação de oportunidades e direcionadores estratégicos. Minha atuação envolve transformar dados de diferentes fontes em informações e insights que apoiem decisões relacionadas à expansão, posicionamento de marcas, desempenho e sustentabilidade do portfólio. Também participo da construção de indicadores, relatórios e materiais analíticos para suporte às discussões estratégicas e desenvolvo o portal da área em Python, centralizando informações e soluções analíticas para ampliar a eficiência e acessibilidade dos dados.

        <p style='text-align: justify;'>
        Minha atuação envolve a integração de ferramentas e linguagens como Python, SQL, Excel, Databricks e VBA para estruturar, tratar e analisar grandes volumes de dados, transformando informações brutas em análises claras, confiáveis e acionáveis. Tenho experiência na utilização do Power BI para desenvolvimento de dashboards e relatórios analíticos, com foco não apenas na visualização, mas na construção de narrativas que apoiem decisões estratégicas e operacionais. Também utilizo Python para automação de processos, desenvolvimento de soluções analíticas e criação de aplicações voltadas à disponibilização e exploração de dados.

        <p style='text-align: justify;'>
        Ao longo da minha experiência, também atuei na organização e consolidação de dados provenientes de múltiplas fontes — incluindo dados internos, dados abertos, informações de consultorias e bases operacionais — garantindo consistência, rastreabilidade e qualidade das análises. Em projetos anteriores, atuei com dados dos setores energético e público, desenvolvendo análises de cenários, indicadores, estudos territoriais e soluções para problemas complexos. Além disso, venho incorporando o uso de inteligência artificial no meu dia a dia para otimizar processos analíticos, acelerar o desenvolvimento de soluções, automatizar atividades e ampliar a geração de insights.

        <p style='text-align: justify;'>
        Minha experiência também envolve a construção de soluções end-to-end, desde a identificação e estruturação do problema, coleta e tratamento dos dados, desenvolvimento da análise e criação de visualizações até a disponibilização das informações para os usuários finais. Essa visão integrada me permite compreender tanto os aspectos técnicos de uma solução quanto as necessidades de quem utilizará os resultados para tomar decisões.

        <p style='text-align: justify;'>
        Trabalho de forma colaborativa com equipes multidisciplinares, conectando áreas técnicas e de negócio, sempre com foco em traduzir dados complexos em informações acessíveis. Tenho como pilares o comprometimento, a curiosidade e o aprendizado contínuo, buscando constantemente evoluir tecnicamente e ampliar minha visão de negócio. Acredito que meu principal diferencial está na capacidade de combinar uma base técnica sólida com pensamento analítico e visão estratégica, utilizando dados e tecnologia não apenas para gerar informações, mas para apoiar decisões, identificar oportunidades e gerar impacto real para o negócio.
        </p>
        """, unsafe_allow_html=True)



    with tab2:
        st.markdown("""
            <style>
            /* Caixa do expander */
            div[data-testid="stExpander"] {
                border-radius: 10px;
                border: 1px solid rgba(0,194,255,0.2);
                background-color: rgba(0,194,255,0.03);
                transition: all 0.3s ease;
                margin-bottom: 10px;
                overflow: hidden;
            }

            /* Hover */
            div[data-testid="stExpander"]:hover {
                background-color: rgba(0,194,255,0.06);
                transform: translateY(-2px);
            }

            /* Quando aberto (ajuste correto) */
            div[data-testid="stExpander"] details[open] {
                border: 1px solid #00C2FF;
                background-color: rgba(0,194,255,0.02);
            }

            div[data-testid="stExpander"] summary * {
                font-weight: 700 !important;
                font-size: 16px !important;
            }
            </style>
        """, unsafe_allow_html=True)
        st.header("Experiências Profissionais")

        with st.expander("Ânima Educação (2024-Atual)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_anima}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 50% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            st.markdown("""
            <p style='text-align: justify;'>

            <p style='text-align: justify;'>
            Atualmente, atuo como Analista de Inteligência de Mercado Senior na Ânima Educação, dentro da área de Estratégia, com foco em análise de dados, inteligência de mercado e suporte à tomada de decisão. Minha atuação envolve a transformação de dados de diferentes fontes em informações e insights para apoiar estudos estratégicos, análises de portfólio, avaliação de performance, identificação de oportunidades e direcionamento do negócio.

            <p style='text-align: justify;'>
            Trabalho com análises de portfólio e estudos de mercado, realizando cruzamentos de bases, análises comparativas, avaliação de indicadores, tendências e cenários competitivos. Utilizo dados para investigar oportunidades, compreender comportamentos e apoiar discussões relacionadas à expansão, posicionamento de marcas e sustentabilidade do portfólio.

            <p style='text-align: justify;'>
            Também atuo no desenvolvimento e evolução do portal da área utilizando Python, estruturando soluções para centralizar informações, automatizar processos e facilitar o acesso aos estudos e indicadores pela equipe. Nesse contexto, trabalho com Python, Databricks e Excel para tratamento, consolidação, análise e disponibilização de dados, buscando aumentar a eficiência e a confiabilidade dos processos analíticos.

            <p style='text-align: justify;'>
            Minha atuação combina análise quantitativa, visão de negócio e desenvolvimento de soluções, buscando transformar dados complexos em análises claras e acionáveis. Também participo da construção de indicadores, relatórios e materiais executivos, contribuindo para que diferentes áreas e lideranças tenham informações confiáveis para apoiar decisões estratégicas.

            <p style='text-align: justify;'>
            Essa experiência tem ampliado minha capacidade de conectar tecnologia, dados e estratégia, atuando desde a estruturação e exploração das informações até a interpretação dos resultados e geração de recomendações para o negócio.
            
            </p>
            """, unsafe_allow_html=True)
            
            

        with st.expander("Grupo BC Energia (2024-2026)"):
            
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_bc}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 00% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            st.markdown("""
            <p style='text-align: justify;'>
            <br>
            Atuei na área de Middle Office com forte foco em análise de dados aplicada ao mercado de energia, dando suporte direto à formação de preços e à tomada de decisão estratégica. Minha atuação envolvia a coleta, tratamento e consolidação de dados provenientes de múltiplas fontes — incluindo dados energéticos, elétricos, hidrológicos, dados abertos e informações de consultorias — garantindo consistência, rastreabilidade e qualidade das bases utilizadas nas análises.

            <p style='text-align: justify;'>
            Fui responsável por estruturar e manter bases históricas utilizadas em estudos de projeção do PLD, organizando variáveis relevantes e permitindo análises comparativas entre cenários atuais e períodos passados com características semelhantes. Esse trabalho exigia não apenas o tratamento técnico dos dados, mas também uma análise crítica para identificar padrões, outliers e possíveis inconsistências que pudessem impactar as projeções.

            <p style='text-align: justify;'>
            Desenvolvi relatórios diagnósticos e prognósticos com foco na interpretação das condições eletroenergéticas e hidrometeorológicas, avaliando impactos no comportamento dos preços e apoiando diretamente áreas como trading, precificação e inteligência de mercado. Essas análises eram utilizadas tanto internamente quanto como suporte em interações com clientes e stakeholders.
            
            <p style='text-align: justify;'>
            Também atuei na criação de dashboards interativos em Power BI, estruturando visualizações voltadas ao acompanhamento de indicadores-chave e cenários de preço. Os dashboards eram construídos com foco em clareza, usabilidade e apoio à decisão, permitindo análises rápidas e comparações entre diferentes variáveis e horizontes de tempo.
            
            <p style='text-align: justify;'>
            Além disso, desenvolvi automações em Python para coleta, tratamento e armazenamento de dados, incluindo integração com APIs e execução de queries SQL (via SQLite) dentro do próprio código. Isso reduziu significativamente o esforço manual, aumentou a frequência de atualização das bases e melhorou a confiabilidade das análises.

            <p style='text-align: justify;'>
            Participei ativamente de reuniões técnicas com instituições do setor elétrico e de discussões internas, atuando como ponte entre dados e negócio, traduzindo informações complexas em insights claros e acionáveis. Também contribuí na organização de rotinas de execução de modelos, padronização de processos analíticos e disseminação de boas práticas no uso de dados.                        
            </p>
            
                        
            """, unsafe_allow_html=True)

            if "img_index" not in st.session_state:
                st.session_state.img_index = 0

            imagens = [
            "BIs/Carga1H.png",
            "BIs/Carga2H.png",
            "BIs/Carga1F.png",
            "BIs/Carga2F.png",
            "BIs/Carga3F.png",
            "BIs/Carga4F.png",
            "BIs/EARM1H.png",
            "BIs/EARM2H.png",
            "BIs/EARM3H.png",
            "BIs/EARM4H.png",
            "BIs/ENA1H.png",
            "BIs/ENA2H.png",
            "BIs/ENA3H.png",
            "BIs/ENA1F.png",
            "BIs/ENA2F.png",
            "BIs/ENA3F.png",
            "BIs/Hidrologia1.png",
            "BIs/PLD1H.png",
            "BIs/PLD2H.png",
            "BIs/Precip1F.png",
            "BIs/Precip1H.png",
            "BIs/Precip2H.png",
            "BIs/RodadaPreco1.png",
            ]
            

            st.markdown("<p style='text-align: center;'> <u><b>Dashboards desenvolvidos</b></u>", unsafe_allow_html=True)
            col1, col2, col3 = st.columns([1,18,1])

            with col1:
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                if st.button("◀"):
                    st.session_state.img_index = (st.session_state.img_index - 1) % len(imagens)

            with col2:
                st.image(imagens[st.session_state.img_index], use_container_width=True)

            with col3:
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                st.write("")
                if st.button("▶"):
                    st.session_state.img_index = (st.session_state.img_index + 1) % len(imagens)

        with st.expander("Fundação Vanzolini (2024-2026)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_vanzolini}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 50% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            st.markdown("""
            <p style='text-align: justify;'>
        
            <p style='text-align: justify;'>          
            Atuei como analista e, em determinados períodos, como coordenador em projetos voltados ao setor público e a instituições estratégicas, como SABESP, PRODESP, prefeituras municipais e operações portuárias (CODEBA), com foco na aplicação de análise de dados para suporte à gestão e à tomada de decisão. Minha atuação envolvia tanto a execução técnica quanto a coordenação de equipes, distribuindo atividades, acompanhando entregas e garantindo a qualidade e aderência dos resultados aos objetivos dos projetos.

            <p style='text-align: justify;'>
            No aspecto técnico, utilizei Python para coleta, tratamento, organização e análise de dados provenientes de diferentes fontes, estruturando bases consistentes para estudos e relatórios. Em projetos específicos, também trabalhei com geolocalização e análise espacial, utilizando bibliotecas de Python e ferramentas como QGIS para manipulação de dados geográficos, geração de mapas e suporte a análises territoriais, contribuindo para estudos com dimensão espacial relevante.

            <p style='text-align: justify;'>
            Além disso, participei da construção de soluções que incorporavam inteligência artificial como apoio à análise e à automação de etapas operacionais, com o objetivo de aumentar a eficiência dos processos, reduzir o tempo de execução e padronizar entregas analíticas. Essas iniciativas contribuíram para melhorar a produtividade das equipes e a consistência dos resultados entregues.
            
            <p style='text-align: justify;'>
            Também tive participação ativa na elaboração de documentos técnicos, relatórios especializados e materiais institucionais, traduzindo análises complexas em conteúdos claros e estruturados para diferentes públicos. Paralelamente, atuei no desenvolvimento de cursos e materiais didáticos, contribuindo para a capacitação técnica de profissionais e para a disseminação de conhecimento em contextos públicos e organizacionais.
            
            <p style='text-align: justify;'>
            Essa experiência combinou atuação analítica, coordenação de equipes e produção de conteúdo técnico, sempre com foco em gerar valor por meio do uso estruturado de dados, da padronização de processos e da melhoria contínua das entregas.                        
            </p>
            
                        
            """, unsafe_allow_html=True)

        with st.expander("Comerc Energia (2021-2022)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_comerc}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 00% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown("""
            <br>       
            <p style='text-align: justify;'>          
            Atuei na área de Gestão de Geradores, com foco na análise e interpretação de dados operacionais e regulatórios de ativos de geração de energia. Minha responsabilidade envolvia o acompanhamento do desempenho dos ativos, organização e consolidação de informações técnicas, além da elaboração de relatórios especializados voltados tanto para suporte interno quanto para atendimento a clientes e apoio à assessoria regulatória.

            <p style='text-align: justify;'>
            No dia a dia, trabalhei com dados relacionados à operação e à performance dos ativos, estruturando análises que permitiam avaliar indicadores de eficiência, conformidade regulatória e condições operacionais. Essas análises eram utilizadas como base para suporte à tomada de decisão, contribuindo para maior clareza sobre o desempenho dos ativos e identificação de oportunidades de melhoria.

            <p style='text-align: justify;'>
            Participei ativamente da interface com diferentes áreas, promovendo a integração entre times técnicos, regulatórios e comerciais, especialmente em discussões relacionadas à estratégia de comercialização de energia. Nesse contexto, o uso de dados foi essencial para embasar decisões e alinhar expectativas entre áreas, garantindo maior consistência nas estratégias adotadas.
            
            <p style='text-align: justify;'>
            Também atuei na otimização de processos internos por meio da implementação de automações utilizando VBA e Python, reduzindo atividades manuais, padronizando rotinas operacionais e aumentando a confiabilidade das entregas. Essas automações contribuíram para ganhos relevantes de eficiência, permitindo maior foco em análises estratégicas e menos esforço em tarefas repetitivas.
            
            <p style='text-align: justify;'>
            De forma geral, minha atuação combinou análise de dados, suporte regulatório, automação de processos e interface com áreas de negócio, sempre com foco na qualidade da informação, eficiência operacional e apoio à tomada de decisão.                        
            </p>
            
                        
            """, unsafe_allow_html=True)
        
        with st.expander("Renova Consultoria (2021)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_renova}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 00% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
        
            <p style='text-align: justify;'>          
            Trabalho temporário voltado à automatização de processos e cálculos em um sistema de usinas de biomassa, com foco na padronização e agilidade no tratamento de planilhas operacionais. Atuei no desenvolvimento de soluções em VBA (Visual Basic for Applications) para automatizar rotinas repetitivas, estruturar cálculos e reduzir intervenções manuais, contribuindo para maior consistência e confiabilidade das informações utilizadas nas análises e controles internos.
            </p>
            
                        
            """, unsafe_allow_html=True)

        with st.expander("PIBIC - CNPQ (2018-2021)"):
            col1, col2, col3 = st.columns([1,2,1])

            with col2:
                st.markdown(f"""
                <div style="text-align: center;">
                    <img src="data:image/png;base64,{img_pibic}" style="
                        width:100px;
                        height:100px;
                        border-radius:50%;
                        object-fit:cover;
                        object-position: 50% 20%;
                        border:1px solid #ddd;
                        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
                    ">
                </div>
                """, unsafe_allow_html=True)
            st.markdown("""
            <p style='text-align: justify;'>
    
            <p style='text-align: justify;'>          
            Projeto de pesquisa com foco na aplicação de técnicas de análise de dados e Machine Learning voltadas à modelagem de variáveis ambientais, com ênfase na predição de irradiação solar. Em uma primeira etapa, participei do desenvolvimento de Redes Neurais Artificiais, realizando desde a coleta e organização dos dados até o pré-processamento, definição de variáveis, treinamento dos modelos e avaliação de desempenho. Essa fase envolveu experimentação com diferentes arquiteturas e parâmetros, buscando compreender o comportamento dos modelos e sua capacidade de generalização.

            <p style='text-align: justify;'>
            Ao longo do projeto, utilizei Python como principal ferramenta, estruturando pipelines de dados para tratamento, limpeza e preparação das bases, além da implementação dos modelos de Machine Learning. Posteriormente, evoluí para a utilização de bibliotecas prontas, como scikit-learn, o que permitiu maior eficiência no desenvolvimento, foco na validação dos resultados e comparação entre diferentes abordagens de modelagem, mantendo atenção à qualidade dos dados e à consistência das previsões geradas.

            <p style='text-align: justify;'>
            Além da parte de modelagem, participei da análise crítica dos resultados, avaliando métricas de desempenho e identificando limitações dos modelos frente a variações naturais dos dados ambientais, como sazonalidade e condições climáticas atípicas. Essa etapa foi essencial para interpretar os resultados de forma adequada e contextualizada.
            
            <p style='text-align: justify;'>
            Em um projeto complementar, utilizei a ferramenta PVSyst para realizar um estudo de eficiência energética e análise do potencial de geração de energia solar nos edifícios da UNIFESP, campus Santos. O trabalho envolveu a simulação de cenários de geração fotovoltaica, considerando variáveis como irradiação solar, características dos sistemas e condições locais. A partir disso, foram elaboradas análises comparativas que permitiram avaliar o desempenho energético e o potencial de aproveitamento da energia solar, contribuindo para a compreensão de viabilidade técnica e apoio à tomada de decisão no contexto institucional.
            
            <p style='text-align: justify;'>
            De forma geral, a experiência integrou conceitos de ciência de dados, modelagem estatística, simulação energética e análise de cenários, reforçando minha capacidade de trabalhar com dados complexos, estruturar análises e extrair insights relevantes para diferentes contextos.                        
            </p>
            
                        
            """, unsafe_allow_html=True)
        
    with tab3:
        with st.expander("Portal de Inteligência de Mercado - Portfolio Insights"):
                    st.markdown("<p style='text-align: center;'> <u><b>Sistema de Controle de Pizzaria</b></u>", unsafe_allow_html=True)
                    
                    st.markdown("""
                    <p style='text-align: justify;'>
                    O Portfolio Insights é um portal interno de Inteligência de Mercado desenvolvido para centralizar dados, análises e processos relacionados à gestão do portfólio acadêmico, transformando informações distribuídas em diferentes fontes e atividades operacionais em uma experiência única, estruturada e orientada à tomada de decisão. A solução foi desenvolvida com o objetivo de reduzir processos manuais, centralizar informações e proporcionar maior agilidade, padronização e confiabilidade às atividades realizadas pelas equipes.
                    <p style='text-align: justify;'>
                    O projeto surgiu a partir da necessidade de transformar processos que anteriormente dependiam de consultas, planilhas, manipulações manuais e diferentes fontes de informação em fluxos digitais estruturados e integrados. Dessa forma, o portal permite que os usuários consultem grandes volumes de dados, apliquem filtros, visualizem indicadores e análises, interajam com tabelas, preencham informações diretamente pela aplicação e trabalhem com arquivos Excel, mantendo as informações centralizadas em uma base estruturada.
                    <p style='text-align: justify;'>
                    Mais do que um dashboard, o Portfolio Insights foi concebido como uma ferramenta de apoio ao negócio, conectando dados, regras de negócio, análises e processos operacionais em uma única aplicação. A solução busca aproximar a análise de dados da rotina dos usuários, permitindo que diferentes etapas do processo sejam executadas diretamente no portal, reduzindo a necessidade de alternar entre diferentes ferramentas e fontes de informação.
                    <p style='text-align: justify;'>
                    Do ponto de vista funcional, a aplicação permite trabalhar com diferentes dimensões do portfólio acadêmico, oferecendo recursos de consulta, filtragem e análise das informações. Entre os recursos desenvolvidos estão tabelas interativas, filtros por diferentes atributos, edição de informações, validações de preenchimento, upload e download de arquivos Excel e mecanismos para registro de alterações. Essa estrutura proporciona maior autonomia aos usuários e permite que as informações sejam manipuladas de maneira mais organizada e padronizada.
                    <p style='text-align: justify;'>            
                    Na parte de dados, a aplicação utiliza Python e Pandas para tratamento, transformação, organização e validação das informações, enquanto o Databricks é utilizado como ambiente de consulta, processamento e persistência dos dados. A integração com SQL permite realizar consultas e trabalhar com grandes volumes de informações de maneira estruturada. O Excel permanece integrado ao processo como mecanismo complementar de entrada e atualização de dados, permitindo que arquivos sejam carregados, processados e posteriormente disponibilizados para download quando necessário.
                    <p style='text-align: justify;'>            
                    A aplicação também foi desenvolvida buscando proporcionar uma experiência de utilização mais próxima de um sistema web tradicional. Para isso, foram utilizados HTML, CSS e Bootstrap Icons, permitindo personalizar elementos visuais e componentes da interface além das possibilidades padrão do Streamlit. Foram desenvolvidos componentes interativos, tabelas editáveis, filtros, botões, indicadores e diferentes fluxos de navegação, criando uma interface mais adequada à rotina dos usuários e às necessidades específicas do negócio.
                    <p style='text-align: justify;'>            
                    Outro ponto importante do projeto é a automação e redução de atividades manuais. O portal incorpora validações de estrutura, tratamento de dados, aplicação de regras de negócio e controles de preenchimento, reduzindo etapas que anteriormente precisavam ser executadas manualmente em planilhas ou por meio de consultas independentes. O sistema também foi estruturado para identificar alterações efetivamente realizadas antes de persistir informações, evitando atualizações desnecessárias na base e tornando o processo de gravação mais controlado e eficiente.
                    <p style='text-align: justify;'>            
                    A arquitetura da solução combina diferentes áreas do desenvolvimento e da análise de dados, envolvendo engenharia de dados, desenvolvimento de aplicações, tratamento e análise de dados, automação de processos e visualização de informações. Essa integração permite que o portal não apenas apresente indicadores, mas também participe diretamente dos processos que geram e modificam os dados utilizados pelas equipes.
                    <p style='text-align: justify;'>            
                    Como resultado, o Portfolio Insights proporciona uma estrutura mais centralizada, padronizada, rastreável e eficiente para gestão das informações do portfólio acadêmico. A redução de manipulações manuais, a integração com o Databricks, a utilização do Excel como mecanismo complementar e a possibilidade de executar diferentes etapas diretamente pela aplicação contribuem para processos mais rápidos e organizados, além de facilitar o acesso às informações necessárias para análises e decisões estratégicas.                    
                                                       
                    </p>            
                         
                    """, unsafe_allow_html=True)
                    st.video("BIs/portfolioinsight.mp4")


        with st.expander("Sistema de Controle de Pizzaria"):
            st.markdown("<p style='text-align: center;'> <u><b>Sistema de Controle de Pizzaria</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            O projeto consiste em um sistema completo de gestão operacional e financeira desenvolvido para uma pizzaria tradicional com mais de duas décadas de atuação, com o objetivo de modernizar e centralizar todos os processos de pedidos, atendimento e controle de caixa. A solução foi projetada para substituir processos manuais por um fluxo digital integrado, aumentando a eficiência operacional, reduzindo erros e fornecendo uma visão analítica detalhada do negócio em tempo real.
            <p style='text-align: justify;'>
            Do ponto de vista funcional, o sistema contempla toda a operação da pizzaria, abrangendo os principais canais de venda: delivery, retirada, salão e rodízio. No delivery, o sistema organiza os pedidos por tipo de pagamento e entrega, permitindo o controle de faturamento separado entre dinheiro, PIX e cartão, além de diferenciar pedidos de entrega e retirada. Isso possibilita uma análise mais precisa da lucratividade por modalidade e facilita a gestão de custos operacionais associados às entregas.
            <p style='text-align: justify;'>
            No atendimento de salão, o sistema permite o controle completo das mesas e consumo interno, registrando pedidos de forma estruturada e separando automaticamente os valores por forma de pagamento. Essa funcionalidade garante maior organização no atendimento presencial, além de facilitar o fechamento do caixa e a conferência de comandas. Já no módulo de rodízio, o sistema contabiliza automaticamente os clientes por categoria (adultos e crianças), aplicando regras de equivalência para cálculo de consumo e gerando métricas específicas de faturamento desse modelo de serviço, que é bastante relevante para o negócio.
            <p style='text-align: justify;'>
            Além disso, o sistema integra o controle de retirada, permitindo acompanhar os pedidos feitos para retirada no balcão, com separação de faturamento e forma de pagamento. Essa segmentação completa dos canais de venda proporciona uma visão detalhada da operação, permitindo identificar quais modalidades são mais rentáveis e quais demandam maior atenção operacional.
            <p style='text-align: justify;'>            
            Na parte financeira, o sistema consolida todos os dados em um dashboard interativo desenvolvido com interface gráfica moderna, permitindo a visualização de métricas como faturamento total, faturamento por forma de pagamento, número de pedidos por categoria e custos operacionais, como custo estimado de delivery. O painel também permite filtragem por período, possibilitando análises históricas e comparativas de desempenho.
            <p style='text-align: justify;'>            
            Um dos destaques do projeto é o módulo de fechamento de caixa, que automatiza o controle financeiro diário. Nele, é possível visualizar o faturamento consolidado e registrar despesas operacionais de forma dinâmica e flexível, com inclusão de múltiplas categorias e responsáveis. O sistema calcula automaticamente o total de despesas e o saldo final do caixa, além de permitir a geração de relatórios detalhados e impressão em impressora térmica, facilitando a conferência física e o controle administrativo.
            <p style='text-align: justify;'>            
            Do ponto de vista técnico, o sistema foi desenvolvido em Python utilizando PySide6 para a construção da interface gráfica, explorando fortemente componentes como QMainWindow, QDialog, QScrollArea, QGridLayout e QFrame para construção de uma UI moderna e responsiva. A persistência de dados é realizada através de arquivos JSON, garantindo simplicidade e flexibilidade no armazenamento das informações operacionais. O projeto também faz uso de manipulação de datas, controle de estados e lógica de negócio estruturada para separar corretamente os fluxos de venda. Para impressão, foi utilizada a biblioteca QPrinter, permitindo integração com impressoras térmicas utilizadas no ambiente comercial.
            <p style='text-align: justify;'>            
            Como resultado, o sistema trouxe ganhos significativos para a operação da pizzaria, como maior controle sobre todos os canais de venda, redução de falhas humanas no fechamento de caixa, automatização de processos financeiros e operacionais, além de uma visão gerencial muito mais clara e estratégica do negócio. A integração entre delivery, salão, retirada e rodízio em uma única plataforma permite uma gestão centralizada, eficiente e escalável, elevando o nível de profissionalização da operação.                    
                                                
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/Pizzaria.mp4")

        with st.expander("Dashboards de RH"):
            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Recursos Humanos</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Este projeto consiste no desenvolvimento de um dashboard interativo de Recursos Humanos no Power BI, construído a partir de dados fictícios, com o objetivo de demonstrar não apenas domínio técnico em análise de dados, mas também capacidade de construção de soluções analíticas com foco em experiência do usuário e storytelling.
            <p style='text-align: justify;'>
            O painel foi estruturado para oferecer uma visão completa e integrada da força de trabalho, contemplando indicadores-chave como headcount, admissões, desligamentos, turnover, média de idade e distribuição por gênero. A modelagem dos dados foi realizada com base em boas práticas, utilizando DAX para construção de medidas dinâmicas e inteligentes, capazes de responder automaticamente aos filtros aplicados, garantindo consistência e confiabilidade nas análises.
            <p style='text-align: justify;'>
            Um dos diferenciais do projeto está na utilização avançada de DAX para cálculos comparativos e acumulados, como análises ano contra ano (YoY), além da criação de métricas customizadas voltadas para o contexto de Recursos Humanos. Essas medidas permitem uma leitura mais estratégica dos dados, indo além da simples visualização e apoiando interpretações mais profundas sobre o comportamento da organização ao longo do tempo.
            <p style='text-align: justify;'>
            No aspecto visual, o dashboard foi cuidadosamente desenhado para simular interfaces modernas de produtos digitais. Foram incorporados elementos de HTML e CSS dentro do Power BI para criação de componentes personalizados, como cards interativos, indicadores com variação percentual, efeitos de hover e elementos visuais dinâmicos. Essa abordagem permitiu elevar significativamente o nível estético do painel, aproximando-o de soluções utilizadas em ambientes corporativos mais sofisticados.
            <p style='text-align: justify;'>            
            A experiência do usuário foi uma prioridade durante o desenvolvimento. O layout foi organizado de forma a facilitar a leitura e a navegação, com hierarquia visual clara, uso consistente de cores e espaçamentos, além de interações intuitivas por meio de filtros segmentados. O usuário consegue explorar os dados por departamento, período e outras dimensões relevantes, com respostas imediatas em todos os visuais.
            <p style='text-align: justify;'>            
            O dashboard também incorpora diferentes tipos de visualização para atender a múltiplos objetivos analíticos, incluindo gráficos de barras, funil, rosca e mapas geográficos. O uso do mapa permite visualizar a distribuição dos colaboradores por localização, agregando uma camada espacial à análise. Já os gráficos de performance, recrutamento e satisfação fornecem insights sobre qualidade da força de trabalho, eficiência de aquisição de talentos e clima organizacional.
            <p style='text-align: justify;'>            
            Outro ponto relevante é a preocupação com consistência visual e construção de identidade, utilizando padrões de design como bordas arredondadas, sombras sutis e microinterações, o que contribui para uma interface mais profissional e agradável. Esse cuidado demonstra não apenas habilidade técnica, mas também sensibilidade para aspectos de design e usabilidade, cada vez mais valorizados na área de dados.
            <p style='text-align: justify;'>            
            De forma geral, este projeto evidencia a capacidade de transformar dados em informação estratégica por meio de uma combinação sólida de modelagem, análise e design. Mais do que um exercício técnico, o dashboard foi desenvolvido com mentalidade de produto, buscando entregar valor real ao usuário final por meio de clareza, interatividade e estética refinada.                    
                                                
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/HR1.mp4")


        with st.expander("Dashboards de Carga"):
            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Carga Líquida</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise da previsão de carga líquida, com foco nas variações diárias e horárias entre diferentes modelos e datas de rodada.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo de variações, comparações entre modelos e análise temporal. Foram aplicadas técnicas de tratamento de dados, filtros dinâmicos e segmentações, permitindo uma navegação interativa e flexível.
            <p style='text-align: justify;'>
            O objetivo do dashboard é comparar cenários de previsão, identificar diferenças entre modelos e analisar o comportamento da carga ao longo do tempo, apoiando a tomada de decisão e a interpretação das variações do sistema.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Carga Bruta e Temperatura</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise da carga bruta com foco na correlação com a temperatura, permitindo avaliar variações horárias e diárias entre diferentes modelos e datas de rodada.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo de variações, comparações entre cenários e integração de variáveis climáticas. Foram aplicadas técnicas de organização de dados, filtros dinâmicos e segmentações, possibilitando uma análise interativa e exploratória.
            <p style='text-align: justify;'>
            O objetivo do dashboard é identificar padrões e relações entre carga e temperatura, avaliando possíveis correlações e apoiando a interpretação do impacto de fatores climáticos no consumo de energia.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida2.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Carga Semanal Prevista</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para acompanhamento da previsão de carga semanal, permitindo a comparação contínua entre valores previstos e realizados ao longo da semana operativa.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo de variações, consolidação de indicadores e análise de aderência entre modelos (DECOMP) e dados realizados (IPDO). Foram aplicadas técnicas de atualização dinâmica, comparações históricas e uso de filtros interativos para exploração dos dados.
            <p style='text-align: justify;'>
            O objetivo do dashboard é monitorar a evolução diária das previsões, avaliar desvios (delta) entre previsto e realizado e analisar a acurácia dos modelos ao longo do tempo, apoiando a tomada de decisão e o acompanhamento operacional.           
            </p>                           
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida3.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Carga Estrutural</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise da previsão da carga estrutural, integrando diferentes visões temporais e comparativas entre dados históricos e projeções futuras.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores, análise de variações e comparação entre cenários. Foram integradas múltiplas fontes de dados, incluindo projeções do PEN, revisões do DECOMP e indicadores macroeconômicos como o PIB (Focus), além da aplicação de filtros dinâmicos e segmentações para exploração interativa.
            <p style='text-align: justify;'>
            O objetivo do dashboard é permitir o acompanhamento da evolução das projeções de carga, avaliar revisões ao longo do tempo e analisar a consistência entre diferentes cenários, apoiando a interpretação do comportamento estrutural da demanda de energia.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida4.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Histórico de Carga</b></u>", unsafe_allow_html=True)

            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise do comportamento da carga de energia, com foco na visualização da distribuição entre subsistemas e na evolução temporal do consumo.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores diários e mensais, além de permitir comparações entre períodos e entre diferentes regiões do sistema. Foram aplicadas técnicas de estruturação de dados, filtros dinâmicos e interatividade por meio de tooltips, possibilitando uma navegação intuitiva e exploratória.
            <p style='text-align: justify;'>
            O objetivo do dashboard é fornecer uma visão clara e acessível do consumo de energia, permitindo identificar padrões, tendências e a representatividade de cada subsistema, apoiando análises comparativas e a interpretação do comportamento do Sistema Interligado Nacional ao longo do tempo.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/CargaLiquida5.mp4")



        with st.expander("Dashboards de EARM (Energia de Armazenamento)"):
            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Histórico de EARM</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para acompanhamento do nível de energia de armazenamento (EARM), permitindo a análise histórica diária e mensal por subsistema.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores, comparações temporais e análise de sazonalidade. Foram aplicados filtros dinâmicos de período, subsistema e tipo de grandeza (percentual ou MWm), possibilitando uma navegação interativa e flexível.
            <p style='text-align: justify;'>
            O objetivo do dashboard é monitorar o comportamento dos reservatórios ao longo do tempo, comparar níveis entre diferentes períodos e apoiar a análise da disponibilidade energética do sistema.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/EARM1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Acompanhamento Diário de EARM</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para acompanhamento das variações do nível dos reservatórios (EARM) por subsistema, com foco em comparações rápidas e objetivas.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo das variações diárias em MWm e percentual. Foram aplicadas técnicas de organização visual e indicadores gráficos para facilitar a interpretação dos dados.
            <p style='text-align: justify;'>
            O objetivo do dashboard é permitir a análise ágil do aumento ou redução dos níveis dos reservatórios, apoiando o monitoramento operacional e a tomada de decisão.
                        
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/EARM2H.png")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Acompanhamento EARM por Reservatório</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise detalhada do EARM por reservatório, permitindo a exploração por bacia, subsistema e diferentes granularidades temporais.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores, comparações temporais e cálculo de representatividade dos reservatórios dentro do subsistema. Foram aplicados filtros dinâmicos encadeados (bacia, reservatório e subsistema), além de opções de visualização em MWm e percentual.
            <p style='text-align: justify;'>
            O objetivo do dashboard é aprofundar a análise do comportamento dos reservatórios, permitindo identificar padrões, comparar períodos e avaliar a participação de cada ativo no armazenamento total do sistema.           
            
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/EARM2.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Acompanhamento EARM por Bacia</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise do EARM por bacia do Sistema Interligado Nacional, permitindo o acompanhamento diário, mensal e comparativo entre períodos.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores e comparações temporais. Foram aplicados filtros dinâmicos de período e de grandeza (MWm e percentual), possibilitando uma navegação interativa e flexível.
            <p style='text-align: justify;'>
            O objetivo do dashboard é analisar o comportamento das bacias ao longo do tempo, identificar padrões e apoiar a interpretação da evolução do armazenamento de energia no sistema.
           
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/EARM3.mp4")



        with st.expander("Dashboards de ENA (Energia Natural Afluente)"):
            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Histórico de ENA</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise da ENA do Sistema Interligado Nacional, com foco na comparação entre períodos e na relação com a Média de Longo Termo (MLT).
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores, cálculos em relação à MLT e comparações entre subsistemas. Foram aplicados filtros dinâmicos de período e de grandeza (MWm e percentual da MLT), além de visualizações complementares para análise da participação de cada subsistema no SIN.
            <p style='text-align: justify;'>
            O objetivo do dashboard é acompanhar o comportamento da ENA ao longo do tempo, identificar desvios em relação à MLT e analisar a contribuição de cada subsistema no contexto do sistema elétrico.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/ENA1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Acompanhamento Diário de ENA</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para acompanhamento da variação diária da ENA por subsistema, com foco na comparação em relação ao dia anterior.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo das variações diárias. Foram aplicados filtros de período e recursos visuais complementares, como gráficos de barras, para facilitar a interpretação.
            <p style='text-align: justify;'>
            O objetivo do dashboard é permitir uma análise rápida das oscilações da ENA, apoiando o monitoramento operacional e a identificação de variações relevantes no sistema.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA2H.png")


            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de ENA por Bacia</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para acompanhamento da ENA por bacia, permitindo a análise diária e mensal ao longo do tempo.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores e comparações temporais. Foram aplicados filtros dinâmicos de período e de grandeza (MWm e percentual), além da integração com visualização geográfica para localização das bacias.
            <p style='text-align: justify;'>
            O objetivo do dashboard é analisar o comportamento da ENA por região, comparar períodos e apoiar a interpretação da evolução hidrológica no sistema.O objetivo do dashboard é acompanhar o comportamento da ENA ao longo do tempo, identificar desvios em relação à MLT e analisar a contribuição de cada subsistema no contexto do sistema elétrico.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/ENA2.mp4")


            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Acompanhamento Diário de Previsão de ENA</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise das expectativas futuras de ENA, com base em diferentes modelos e revisões semanais.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores e comparação entre cenários. Foram aplicados filtros dinâmicos por modelo e período, permitindo a análise da evolução das previsões nos últimos dias.
            <p style='text-align: justify;'>
            O objetivo do dashboard é comparar projeções de ENA entre modelos e revisões, permitindo avaliar tendências e variações recentes nas expectativas hidrológicas do sistema.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA1F.png")


            st.markdown("<p style='text-align: center;'> <u><b>Dashboard Comparativo de Previsão de ENA</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise do comportamento futuro da ENA por subsistema, em bases diária e mensal.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para comparação entre modelos de previsão e entre diferentes períodos de publicação. Foram aplicados filtros dinâmicos que permitem alternar entre granularidades e cenários.
            <p style='text-align: justify;'>
            O objetivo do dashboard é comparar projeções de ENA, avaliar variações entre modelos e analisar a evolução das expectativas hidrológicas ao longo do tempo.
            </p>             
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA2F.png")


            st.markdown("<p style='text-align: center;'> <u><b>Dashboard Comparativo de Previsão de ENA por Modelo e Período</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise comparativa das previsões de ENA entre modelos, com foco em valores diários e mensais por subsistema.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo de variações entre modelos, comparação com a MLT e consolidação de indicadores mensais. Foram aplicados filtros dinâmicos por data de rodada e subsistema, permitindo uma análise interativa e detalhada.
            <p style='text-align: justify;'>
            O objetivo do dashboard é comparar previsões entre modelos, avaliar diferenças diárias e mensais e analisar o posicionamento da ENA em relação à média histórica, apoiando a interpretação das expectativas hidrológicas.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/ENA3F.png")
        

        with st.expander("Dashboards de PLD"):
            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Histório de PLD</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise dos preços de energia (PLD e CMO), com foco no acompanhamento diário e comparações mensais por subsistema.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de indicadores e comparação entre variáveis e períodos. Foram aplicados filtros dinâmicos de período e subsistema, permitindo uma navegação interativa e flexível.
            <p style='text-align: justify;'>
            O objetivo do dashboard é monitorar a diferença entre PLD e CMO, analisar sua evolução ao longo do tempo e apoiar a interpretação do comportamento dos preços no sistema elétrico.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/PLD1.mp4")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Acompanhamento de PLD</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para acompanhamento do PLD e CMO, com foco na análise diária e mensal por subsistema.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para consolidação de médias, comparação entre variáveis e análise por diferentes granularidades. Foram aplicados filtros dinâmicos de período, permitindo alternar entre visões mensais e detalhamentos diários.
            <p style='text-align: justify;'>
            O objetivo do dashboard é monitorar o comportamento do PLD ao longo do mês, comparar com o CMO em bases mensais e apoiar análises mais detalhadas em períodos específicos.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.video("BIs/PLD2.mp4")
        

        with st.expander("Dashboards de Precipitação"):
            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Previsão de Precipitação</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise de precipitação, com foco na comparação entre modelos e variações por período e região.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo de diferenças entre modelos e consolidação de indicadores. Foram aplicados filtros dinâmicos por subsistema, período, modelos e datas de rodada, além da integração de dados geoespaciais para associação entre bacias e regiões.
            <p style='text-align: justify;'>
            O objetivo do dashboard é comparar previsões de precipitação entre modelos, analisar variações ao longo do tempo e apoiar a interpretação de cenários hidrológicos.
            </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/Precip1F.png")

            st.markdown("<p style='text-align: center;'> <u><b>Dashboard de Acompanhamento de Precipitação</b></u>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style='text-align: justify;'>
            Dashboard desenvolvido para análise da chuva realizada, com foco no acumulado por bacia e comparação com previsões de diferentes modelos.
            <p style='text-align: justify;'>
            A solução foi construída no Power BI, utilizando modelagem de dados e medidas em DAX para cálculo de acumulados e comparações entre realizado e previsto. Foram aplicados filtros de período e organização dos dados por bacia, permitindo uma análise clara e objetiva.
            <p style='text-align: justify;'>
            O objetivo do dashboard é comparar a precipitação observada com as previsões, avaliando a aderência dos modelos e apoiando a interpretação dos cenários hidrológicos.
                        </p>            
                 
            """, unsafe_allow_html=True)
            st.image("BIs/Precip1H.png")


    with tab4:
        #st.header("Habilidades")
        col1, col2, col3 = st.columns([1,1,1])
        with col2:
            html_code = """
            <div style="
                display: flex;
                justify-content: center;
                align-items: center;
                height: 300px;
                width: 100%;
            ">
            <div id="tagcloud" style="width: 100%; height: 300px;"></div>

            <style>
            #tagcloud span {
                color: #00C2FF !important; /* cor gelo */
                font-weight: bold;
                font-size: 14px;
            }
            </style>

            <script src="https://cdn.jsdelivr.net/npm/TagCloud@2.2.0/dist/TagCloud.min.js"></script>

            <script>
            const container = '#tagcloud';
            const texts = [
                'Python','SQL','Power BI','VBA','ETL','Modelagem','APIs','Office','Automação',
                'Dados','Storytelling', 'Databricks',
                'Comunicação','Trabalho em Equipe','Resolução de Problemas'
            ];

            TagCloud(container, texts, {
                radius: 110,
                maxSpeed: 'fast',
                initSpeed: 'normal',
                direction: 135,
                keep: true
            });
            </script>
            """

            components.html(html_code, height=200)

        st.subheader("Idiomas")
            
        st.write("- Portugês")
        st.progress(1.0)
        st.write("- Inglês")
        st.progress(0.8)
        st.markdown("""
        <p style='text-align: justify;'>
    
        <br>
        </p>
        """, unsafe_allow_html=True)

        
        st.subheader("Linguagens & Ferramentas")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.write("- Python")
            st.write("- SQL")

        with col2:
            st.write("- VBA")
            st.write("- Pacote Office")
        
        with col3:
            st.write("- Power BI")
            st.write("- Tableau")

        with col4:
            st.write("- Databricks")
            st.write("- HTML/CSS")


        st.subheader("IA aplicada a Dados")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- Agentes de IA")
        with col2:
            st.write("- Automação de Processos")

        st.subheader("BI & Análise")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- Análise de Dados")
            st.write("- Visualização de Dados")
            st.write("- Monitoramento e Acompanhamento de KPIs")

        with col2:
            st.write("- Storytelling com Dados")
            st.write("- Definição de Métricas e KPIs")
            st.write("- Identificação de Insights para Negócio")

        st.subheader("Engenharia & Tratamento de Dados")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- ETL")
            st.write("- Modelagem de Dados")
            

        with col2:
            st.write("- APIs")
            st.write("- Automação de Processos")
            


        st.subheader("Soft Skills")

        col1, col2 = st.columns(2)

        with col1:
            st.write("- Trabalho em Equipe")   
            st.write("- Pensamento Crítico")
            st.write("- Comunicação Clara")
            st.write("- Proatividade")
            st.write("- Autonomia")

        with col2:
            st.write("- Pensamento Orientado a Negócio")
            st.write("- Resolução de Problemas")
            st.write("- Pensamento Analítico")
            st.write("- Atenção a Detalhes")
            st.write("- Adaptabilidade")
        

            
            


            

        
    with tab5:
        st.header("Contato")
        st.markdown("""
        <p style='text-align: justify;'>
        Disponível para oportunidades nas áreas de análise de dados, business intelligence e engenharia de dados, com foco em transformar dados em decisões estratégicas. Fique à vontade para entrar em contato para oportunidades, colaborações ou conversas sobre dados e tecnologia. Atualmente, busco oportunidades de trabalho remoto, porém também tenho disponibilidade para locomoção em caso de reuniões ou encontros presenciais.
        </p>
        """, unsafe_allow_html=True)
        st.subheader("Contato direto")
        st.write("📧 Email: leandro_menali@hotmail.com")
        st.write("🔗 LinkedIn: https://www.linkedin.com/in/leandro-menali-ferreira-463355165/")
        st.write("📱 Telefone: (35) 99124-3069")
        st.write("📍 Local: Passos, Minas Gerais, Brasil")
        
        

