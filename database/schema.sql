IF DB_ID('ExoApi') IS NULL CREATE DATABASE ExoApi;
GO
USE ExoApi;
GO

IF OBJECT_ID('dbo.Usuarios', 'U') IS NULL
CREATE TABLE dbo.Usuarios (
    Id        INT IDENTITY(1,1) PRIMARY KEY,
    Email     VARCHAR(255) NOT NULL CONSTRAINT UQ_Usuarios_Email UNIQUE,
    SenhaHash VARCHAR(100) NOT NULL,
    Perfil    VARCHAR(20)  NOT NULL CONSTRAINT DF_Usuarios_Perfil DEFAULT 'User',
    CONSTRAINT CK_Usuarios_Perfil CHECK (Perfil IN ('User', 'Admin'))
);
GO

IF OBJECT_ID('dbo.Projetos', 'U') IS NULL
CREATE TABLE dbo.Projetos (
    Id                  INT IDENTITY(1,1) PRIMARY KEY,
    Nome                NVARCHAR(150)  NOT NULL,
    Descricao           NVARCHAR(1000) NULL,
    DataInicio          DATE           NOT NULL,
    DataPrevisaoTermino DATE           NULL,
    Status              VARCHAR(20)    NOT NULL CONSTRAINT DF_Projetos_Status DEFAULT 'Planejado',
    DataCriacao         DATETIME2      NOT NULL CONSTRAINT DF_Projetos_DataCriacao DEFAULT SYSUTCDATETIME(),
    CONSTRAINT CK_Projetos_Status CHECK (Status IN ('Planejado', 'EmAndamento', 'Concluido', 'Cancelado'))
);
GO