from retrieval.query_metadata import extract_query_metadata


class MetadataFilter:

    def filter(
        self,
        query: str,
        results: list[dict],
    ) -> list[dict]:

        metadata = extract_query_metadata(query)

        # Single-year query:
        # restrict candidates to that document year.
        query_year = metadata.get(
            "document_year"
        )

        if query_year is not None:

            filtered = [
                result
                for result in results
                if result.get(
                    "metadata", {}
                ).get("document_year")
                == query_year
            ]

            # If filtering would eliminate every
            # candidate, retain the original candidates.
            if filtered:
                return filtered

            return results

        # Multi-year comparison query:
        # preserve evidence from every requested year.
        query_years = metadata.get(
            "document_years"
        )

        if query_years:

            filtered = [
                result
                for result in results
                if result.get(
                    "metadata", {}
                ).get("document_year")
                in query_years
            ]

            # Do not apply the filter if it would
            # eliminate all candidates.
            if filtered:
                return filtered

            return results

        # No year specified.
        return results

