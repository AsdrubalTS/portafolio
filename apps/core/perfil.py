"""Datos personales que se muestran en la landing.

Editar este archivo es la única forma necesaria de personalizar el contenido del perfil:
las plantillas solo leen estos valores, así no se repiten en varios lugares.
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class RedSocial:
    nombre: str
    url: str
    icono: str  # Clase de Bootstrap Icons, p. ej. "bi-github"


@dataclass(frozen=True)
class Estadistica:
    valor: int
    etiqueta: str
    icono: str


@dataclass(frozen=True)
class Habilidad:
    nombre: str
    nivel: int  # Porcentaje (0-100) que se muestra en la barra
    detalle: str = ""


@dataclass(frozen=True)
class GrupoHabilidades:
    titulo: str
    habilidades: tuple[Habilidad, ...]


@dataclass(frozen=True)
class Experiencia:
    cargo: str
    organizacion: str
    periodo: str
    logros: tuple[str, ...] = ()
    detalle: str = ""


@dataclass(frozen=True)
class Formacion:
    titulo: str
    institucion: str
    periodo: str = ""
    detalle: str = ""


@dataclass(frozen=True)
class Perfil:
    nombre: str
    titulo: str
    roles: tuple[str, ...]
    descripcion: str
    resumen: tuple[str, ...]
    email: str
    ubicacion: str
    especialidad: str
    stack_principal: str
    formacion_corta: str
    idiomas: str
    redes: tuple[RedSocial, ...] = field(default_factory=tuple)
    estadisticas: tuple[Estadistica, ...] = ()
    habilidades: tuple[GrupoHabilidades, ...] = ()
    experiencia: tuple[Experiencia, ...] = ()
    educacion: tuple[Formacion, ...] = ()
    certificaciones: tuple[Formacion, ...] = ()

    @property
    def roles_typed(self) -> str:
        """Roles en el formato que espera Typed.js (separados por coma)."""
        return ", ".join(self.roles)


PERFIL = Perfil(
    nombre="Asdrúbal Torres Siles",
    titulo="Full Stack Software Engineer",
    roles=(
        "Ingeniero de Software Full Stack",
        "Desarrollador React y TypeScript",
        "Desarrollador Node.js y AWS",
    ),
    descripcion=(
        "Más de 3 años desarrollando aplicaciones web empresariales mantenibles con React, "
        "TypeScript, Node.js y servicios serverless de AWS."
    ),
    resumen=(
        "Soy Ingeniero de Software Full Stack con más de 3 años de experiencia profesional "
        "entregando aplicaciones web empresariales mantenibles para clientes industriales y "
        "financieros. Trabajo con React, SolidJS, TypeScript, Node.js, APIs REST y bases de "
        "datos SQL y NoSQL.",
        "Tengo experiencia en patrones de diseño, optimización de rendimiento, pruebas "
        "unitarias automatizadas, CI/CD y servicios serverless de AWS. Me enfoco en traducir "
        "los requerimientos del cliente en funcionalidades en producción y en resolver "
        "problemas técnicos de raíz.",
    ),
    email="asdtorres97@gmail.com",
    ubicacion="Cartago, Costa Rica",
    especialidad="Desarrollo web Full Stack",
    stack_principal="React, TypeScript, Node.js, AWS",
    formacion_corta="Ingeniería en Sistemas, U. Fidélitas",
    idiomas="Español (nativo), Inglés (C1)",
    redes=(
        RedSocial("GitHub", "https://github.com/AsdrubalTS", "bi-github"),
        RedSocial("LinkedIn", "https://www.linkedin.com/in/atorressiles", "bi-linkedin"),
    ),
    estadisticas=(
        Estadistica(3, "Años de experiencia", "bi-calendar-check"),
        Estadistica(30, "Módulos en producción", "bi-boxes"),
        Estadistica(150, "Endpoints REST", "bi-diagram-3"),
        Estadistica(85, "% de cobertura de pruebas", "bi-check2-circle"),
    ),
    habilidades=(
        GrupoHabilidades(
            "Frontend",
            (
                Habilidad("React", 90, "Componentes reutilizables e interfaces responsive"),
                Habilidad("TypeScript / JavaScript", 90, "Tipado estricto en frontend y backend"),
                Habilidad("SolidJS", 80, "Aplicaciones empresariales reactivas"),
                Habilidad("HTML5 / CSS3", 85, "Diseño responsive a partir de prototipos en Figma"),
            ),
        ),
        GrupoHabilidades(
            "Backend y cloud",
            (
                Habilidad("Node.js / APIs REST", 90, "150+ endpoints con AWS Lambda y API Gateway"),
                Habilidad("AWS", 85, "Lambda, DynamoDB, SQS, SNS, EventBridge, Cognito, CDK"),
                Habilidad("SQL Server / PostgreSQL", 80, "T-SQL, procedimientos e índices"),
                Habilidad("CI/CD y pruebas", 80, "GitHub Actions, Docker, Jest, Postman"),
            ),
        ),
    ),
    experiencia=(
        Experiencia(
            cargo="Full Stack Engineer",
            organizacion="Savvy · Remoto, Cartago",
            periodo="Feb 2023 - Oct 2026",
            detalle="Software a la medida para clientes industriales y financieros.",
            logros=(
                "Entregué más de 30 módulos en producción para una plataforma de recursos "
                "humanos y salud ocupacional que atiende a unos 250 colaboradores.",
                "Diseñé e implementé más de 150 endpoints REST con Node.js, TypeScript, "
                "AWS Lambda y API Gateway.",
                "Optimicé consultas de DynamoDB con índices secundarios globales y reduje los "
                "tiempos de respuesta de unos 7 segundos a menos de 300 milisegundos.",
                "Construí flujos orientados a eventos con SQS, SNS y EventBridge, y automaticé "
                "infraestructura y despliegues con AWS CDK y GitHub Actions.",
                "Desarrollé integraciones RESTlet con Oracle NetSuite (SuiteScript 2.x) que "
                "procesan unas 8.000 transacciones mensuales en nueve tipos de registro.",
                "Automaticé cerca del 90 % de las conciliaciones financieras y reduje el cierre "
                "contable de tres días a uno.",
                "Apliqué Domain-Driven Design y el patrón Repository, con pruebas unitarias en "
                "Jest de más del 85 % de cobertura.",
            ),
        ),
        Experiencia(
            cargo="SQL Server Database Developer",
            organizacion="Architect Technology Solutions (ATS)",
            periodo="Jun 2019 - Dic 2019",
            logros=(
                "Desarrollé y mantuve consultas T-SQL, procedimientos almacenados, funciones y "
                "vistas para aplicaciones de negocio.",
                "Automaticé operaciones de datos y reportes recurrentes con trabajos programados "
                "de SQL Server Agent.",
                "Optimicé consultas mediante índices, análisis de planes de ejecución y ajuste "
                "de procedimientos almacenados.",
            ),
        ),
    ),
    educacion=(
        Formacion(
            titulo="Ingeniería en Sistemas de Computación",
            institucion="Universidad Fidélitas",
            detalle="Plan de estudios y trabajo comunal completados; graduación pendiente.",
        ),
        Formacion(
            titulo="Diplomado en Tecnologías de Información",
            institucion="Colegio Universitario de Cartago (CUC)",
            periodo="2016 - 2019",
        ),
    ),
    certificaciones=(
        Formacion(
            titulo="SC-900: Security, Compliance, and Identity Fundamentals",
            institucion="Microsoft Learn (formación)",
        ),
        Formacion(titulo="Data Fundamentals", institucion="IBM SkillsBuild (certificado)"),
        Formacion(titulo="EF SET: Inglés C1 (68/100)", institucion="EF Education First"),
    ),
)
