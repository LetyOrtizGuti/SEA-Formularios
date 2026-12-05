--
-- PostgreSQL database dump
--

\restrict cVq6wBo4CoBh6bwP4lOEAtcUY7I8qcmkDbPZan8cnL942ynBiLKih8QvwUTOER3

-- Dumped from database version 19.0
-- Dumped by pg_dump version 19.0

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: club_applications; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.club_applications (
    id integer NOT NULL,
    club_name character varying(150) NOT NULL,
    university character varying(150) NOT NULL,
    description text NOT NULL,
    members integer,
    club_website text,
    president character varying(150) NOT NULL,
    email character varying(150) NOT NULL,
    linkedin text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    searchable boolean DEFAULT false NOT NULL,
    share_contact boolean DEFAULT false NOT NULL
);


--
-- Name: club_applications_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.club_applications_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: club_applications_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.club_applications_id_seq OWNED BY public.club_applications.id;


--
-- Name: individual_applications; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.individual_applications (
    id integer NOT NULL,
    name character varying(100) NOT NULL,
    email character varying(150) NOT NULL,
    university character varying(150) NOT NULL,
    degree character varying(150),
    linkedin text,
    motivation text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    searchable boolean DEFAULT false NOT NULL,
    share_contact boolean DEFAULT false NOT NULL
);


--
-- Name: individual_applications_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.individual_applications_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: individual_applications_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.individual_applications_id_seq OWNED BY public.individual_applications.id;


--
-- Name: users; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.users (
    id integer NOT NULL,
    name character varying(150) NOT NULL,
    email character varying(150) NOT NULL,
    password_hash text NOT NULL,
    role character varying(20) DEFAULT 'member'::character varying NOT NULL,
    approved boolean DEFAULT false NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT users_role_check CHECK (((role)::text = ANY ((ARRAY['member'::character varying, 'admin'::character varying])::text[])))
);


--
-- Name: users_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.users_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: users_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.users_id_seq OWNED BY public.users.id;


--
-- Name: club_applications id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.club_applications ALTER COLUMN id SET DEFAULT nextval('public.club_applications_id_seq'::regclass);


--
-- Name: individual_applications id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.individual_applications ALTER COLUMN id SET DEFAULT nextval('public.individual_applications_id_seq'::regclass);


--
-- Name: users id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users ALTER COLUMN id SET DEFAULT nextval('public.users_id_seq'::regclass);


--
-- Name: club_applications club_applications_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.club_applications
    ADD CONSTRAINT club_applications_pkey PRIMARY KEY (id);


--
-- Name: individual_applications individual_applications_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.individual_applications
    ADD CONSTRAINT individual_applications_pkey PRIMARY KEY (id);


--
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (id);


--
-- PostgreSQL database dump complete
--

\unrestrict cVq6wBo4CoBh6bwP4lOEAtcUY7I8qcmkDbPZan8cnL942ynBiLKih8QvwUTOER3

