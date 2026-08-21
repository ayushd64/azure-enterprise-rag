from retrieval.query_metadata import extract_query_metadata


class MetadataFilter:

    def filter(
        self,
        query: str,
        results: list[dict],
    ) -> list[dict]:

        metadata = extract_query_metadata(query)

        query_year = metadata.get(
            "document_year"
        )

        if query_year is None:
            return results

        filtered = [
            result
            for result in results
            if result.get("metadata", {}).get(
                "document_year"
            ) == query_year
        ]

        # If filtering would eliminate every
        # candidate, retain the original candidates.
        if not filtered:
            return results

        return filtered

