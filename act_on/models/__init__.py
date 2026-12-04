from . import enums, unions
from .api1_customevents_request import Api1CustomeventsRequest, Api1CustomeventsRequestDict
from .api1_footer_request import Api1FooterRequest, Api1FooterRequestDict
from .api1_footer_request_add_a_new_footer import Api1FooterRequestAddANewFooter, Api1FooterRequestAddANewFooterDict
from .api1_form_report400_error import Api1FormReport400Error, Api1FormReport400ErrorDict
from .api1_form_report400_error_get_form_report import (
    Api1FormReport400ErrorGetFormReport,
    Api1FormReport400ErrorGetFormReportDict,
)
from .api1_form_report_response import Api1FormReportResponse, Api1FormReportResponseDict
from .api1_form_response import Api1FormResponse, Api1FormResponseDict
from .api1_header_request import Api1HeaderRequest, Api1HeaderRequestDict
from .api1_header_request_add_a_header import Api1HeaderRequestAddAHeader, Api1HeaderRequestAddAHeaderDict
from .api1_image400_error import Api1Image400Error, Api1Image400ErrorDict
from .api1_image400_error_add_an_image import Api1Image400ErrorAddAnImage, Api1Image400ErrorAddAnImageDict
from .api1_image404_error import Api1Image404Error, Api1Image404ErrorDict
from .api1_image404_error_delete_an_image import Api1Image404ErrorDeleteAnImage, Api1Image404ErrorDeleteAnImageDict
from .api1_image_request import Api1ImageRequest, Api1ImageRequestDict
from .api1_image_request_update_an_image import Api1ImageRequestUpdateAnImage, Api1ImageRequestUpdateAnImageDict
from .api1_image_response import Api1ImageResponse, Api1ImageResponseDict
from .api1_image_response_delete_an_image import Api1ImageResponseDeleteAnImage, Api1ImageResponseDeleteAnImageDict
from .api1_image_response_get_an_image import Api1ImageResponseGetAnImage, Api1ImageResponseGetAnImageDict
from .api1_list_optin_request import Api1ListOptinRequest, Api1ListOptinRequestDict
from .api1_list_optout_request import Api1ListOptoutRequest, Api1ListOptoutRequestDict
from .api1_list_record400_error import Api1ListRecord400Error, Api1ListRecord400ErrorDict
from .api1_list_record400_error_model import Api1ListRecord400ErrorModel, Api1ListRecord400ErrorModelDict
from .api1_list_record_response import Api1ListRecordResponse, Api1ListRecordResponseDict
from .api1_list_record_response_add_a_contact import (
    Api1ListRecordResponseAddAContact,
    Api1ListRecordResponseAddAContactDict,
)
from .api1_list_record_response_delete_records_from_a_list import (
    Api1ListRecordResponseDeleteRecordsFromAList,
    Api1ListRecordResponseDeleteRecordsFromAListDict,
)
from .api1_list_record_response_delete_records_from_a_list_with_failed_list_as_failed_list_list import (
    Api1ListRecordResponseDeleteRecordsFromAListWithFailedListAsFailedListList,
    Api1ListRecordResponseDeleteRecordsFromAListWithFailedListAsFailedListListDict,
)
from .api1_list_request import Api1ListRequest, Api1ListRequestDict
from .api1_list_request_update_or_merge_a_list import (
    Api1ListRequestUpdateOrMergeAList,
    Api1ListRequestUpdateOrMergeAListDict,
)
from .api1_list_response import Api1ListResponse, Api1ListResponseDict
from .api1_list_response_update_or_merge_a_list import (
    Api1ListResponseUpdateOrMergeAList,
    Api1ListResponseUpdateOrMergeAListDict,
)
from .api1_list_status400_error import Api1ListStatus400Error, Api1ListStatus400ErrorDict
from .api1_list_status400_error_get_list_upload_status import (
    Api1ListStatus400ErrorGetListUploadStatus,
    Api1ListStatus400ErrorGetListUploadStatusDict,
)
from .api1_logo400_error import Api1Logo400Error, Api1Logo400ErrorDict
from .api1_logo400_error_model import Api1Logo400ErrorModel, Api1Logo400ErrorModelDict
from .api1_logo404_error import Api1Logo404Error, Api1Logo404ErrorDict
from .api1_logo404_error_model import Api1Logo404ErrorModel, Api1Logo404ErrorModelDict
from .api1_logo422_error import Api1Logo422Error, Api1Logo422ErrorDict
from .api1_logo422_error_add_a_logo import Api1Logo422ErrorAddALogo, Api1Logo422ErrorAddALogoDict
from .api1_logo_request import Api1LogoRequest, Api1LogoRequestDict
from .api1_logo_request_update_a_logo import Api1LogoRequestUpdateALogo, Api1LogoRequestUpdateALogoDict
from .api1_logo_response import Api1LogoResponse, Api1LogoResponseDict
from .api1_logo_response_delete_a_logo import Api1LogoResponseDeleteALogo, Api1LogoResponseDeleteALogoDict
from .api1_logo_response_get_a_logo import Api1LogoResponseGetALogo, Api1LogoResponseGetALogoDict
from .api1_logo_response_with_status import Api1LogoResponseWithStatus, Api1LogoResponseWithStatusDict
from .api1_media400_error import Api1Media400Error, Api1Media400ErrorDict
from .api1_media400_error_update_media_file import (
    Api1Media400ErrorUpdateMediaFile,
    Api1Media400ErrorUpdateMediaFileDict,
)
from .api1_media403_error import Api1Media403Error, Api1Media403ErrorDict
from .api1_media403_error_add_a_media_file import Api1Media403ErrorAddAMediaFile, Api1Media403ErrorAddAMediaFileDict
from .api1_media404_error import Api1Media404Error, Api1Media404ErrorDict
from .api1_media404_error_delete_a_media_object import (
    Api1Media404ErrorDeleteAMediaObject,
    Api1Media404ErrorDeleteAMediaObjectDict,
)
from .api1_media_report400_error import Api1MediaReport400Error, Api1MediaReport400ErrorDict
from .api1_media_report400_error_get_media_report import (
    Api1MediaReport400ErrorGetMediaReport,
    Api1MediaReport400ErrorGetMediaReportDict,
)
from .api1_media_report_response import Api1MediaReportResponse, Api1MediaReportResponseDict
from .api1_media_report_timeline400_error import Api1MediaReportTimeline400Error, Api1MediaReportTimeline400ErrorDict
from .api1_media_report_timeline400_error_get_a_media_timeline_report import (
    Api1MediaReportTimeline400ErrorGetAMediaTimelineReport,
    Api1MediaReportTimeline400ErrorGetAMediaTimelineReportDict,
)
from .api1_media_report_timeline_response import Api1MediaReportTimelineResponse, Api1MediaReportTimelineResponseDict
from .api1_media_report_views400_error import Api1MediaReportViews400Error, Api1MediaReportViews400ErrorDict
from .api1_media_report_views400_error_get_a_media_view_report import (
    Api1MediaReportViews400ErrorGetAMediaViewReport,
    Api1MediaReportViews400ErrorGetAMediaViewReportDict,
)
from .api1_media_report_views_response import Api1MediaReportViewsResponse, Api1MediaReportViewsResponseDict
from .api1_media_request import Api1MediaRequest, Api1MediaRequestDict
from .api1_media_request_add_a_media_file import Api1MediaRequestAddAMediaFile, Api1MediaRequestAddAMediaFileDict
from .api1_media_response import Api1MediaResponse, Api1MediaResponseDict
from .api1_media_response_delete_a_media_object import (
    Api1MediaResponseDeleteAMediaObject,
    Api1MediaResponseDeleteAMediaObjectDict,
)
from .api1_media_response_get_media_file import Api1MediaResponseGetMediaFile, Api1MediaResponseGetMediaFileDict
from .api1_media_response_with_status import Api1MediaResponseWithStatus, Api1MediaResponseWithStatusDict
from .api1_medialink400_error import Api1Medialink400Error, Api1Medialink400ErrorDict
from .api1_medialink400_error_add_a_media_link import (
    Api1Medialink400ErrorAddAMediaLink,
    Api1Medialink400ErrorAddAMediaLinkDict,
)
from .api1_medialink_request import Api1MedialinkRequest, Api1MedialinkRequestDict
from .api1_message_report400_error import Api1MessageReport400Error, Api1MessageReport400ErrorDict
from .api1_message_report400_error_model import Api1MessageReport400ErrorModel, Api1MessageReport400ErrorModelDict
from .api1_message_report404_error import Api1MessageReport404Error, Api1MessageReport404ErrorDict
from .api1_message_report404_error_get_message_report_drilldown import (
    Api1MessageReport404ErrorGetMessageReportDrilldown,
    Api1MessageReport404ErrorGetMessageReportDrilldownDict,
)
from .api1_message_report_response import Api1MessageReportResponse, Api1MessageReportResponseDict
from .api1_message_report_response_get_message_report_drilldown import (
    Api1MessageReportResponseGetMessageReportDrilldown,
    Api1MessageReportResponseGetMessageReportDrilldownDict,
)
from .api1_message_request import Api1MessageRequest, Api1MessageRequestDict
from .api1_message_request_update_template_or_draft_message import (
    Api1MessageRequestUpdateTemplateOrDraftMessage,
    Api1MessageRequestUpdateTemplateOrDraftMessageDict,
)
from .api1_message_response import Api1MessageResponse, Api1MessageResponseDict
from .api1_message_send_request import Api1MessageSendRequest, Api1MessageSendRequestDict
from .api1_message_send_request_resend_a_message import (
    Api1MessageSendRequestResendAMessage,
    Api1MessageSendRequestResendAMessageDict,
)
from .api1_page_report400_error import Api1PageReport400Error, Api1PageReport400ErrorDict
from .api1_page_report400_error_get_landing_page_report import (
    Api1PageReport400ErrorGetLandingPageReport,
    Api1PageReport400ErrorGetLandingPageReportDict,
)
from .api1_page_report_response import Api1PageReportResponse, Api1PageReportResponseDict
from .api1_page_response import Api1PageResponse, Api1PageResponseDict
from .api1_subscription_optout_request import Api1SubscriptionOptoutRequest, Api1SubscriptionOptoutRequestDict
from .api1_subscription_setcategories_request import (
    Api1SubscriptionSetcategoriesRequest,
    Api1SubscriptionSetcategoriesRequestDict,
)
from .api1_user_response import Api1UserResponse, Api1UserResponseDict
from .condition import Condition, ConditionDict
from .create_dataset_request_dto import CreateDatasetRequestDto, CreateDatasetRequestDtoDict
from .create_schema_request_dto import CreateSchemaRequestDto, CreateSchemaRequestDtoDict
from .data import Data, DataDict
from .data_query_request_dto import DataQueryRequestDto, DataQueryRequestDtoDict
from .data_ucl_v2_import_definition_response import (
    DataUclV2ImportDefinitionResponse,
    DataUclV2ImportDefinitionResponseDict,
)
from .delete_records_request_dto import DeleteRecordsRequestDto, DeleteRecordsRequestDtoDict
from .details import Details, DetailsDict
from .entry import Entry, EntryDict
from .entry_act_on_api1_image_api import EntryActOnApi1ImageApi, EntryActOnApi1ImageApiDict
from .entry_act_on_api1_media_api import EntryActOnApi1MediaApi, EntryActOnApi1MediaApiDict
from .entry_act_on_api1_page_api import EntryActOnApi1PageApi, EntryActOnApi1PageApiDict
from .ete_v1_email500_error import EteV1Email500Error, EteV1Email500ErrorDict
from .ete_v1_email500_error_ete_request import EteV1Email500ErrorEteRequest, EteV1Email500ErrorEteRequestDict
from .ete_v1_email_response import EteV1EmailResponse, EteV1EmailResponseDict
from .expression import Expression, ExpressionDict
from .failed_list import FailedList, FailedListDict
from .field_definition_dto import FieldDefinitionDto, FieldDefinitionDtoDict
from .filter import Filter, FilterDict
from .http_error_response import HttpErrorResponse, HttpErrorResponseDict
from .http_error_response_error import HttpErrorResponseError, HttpErrorResponseErrorDict
from .incoming_traffic import IncomingTraffic, IncomingTrafficDict
from .input_file_missing import InputFileMissing, InputFileMissingDict
from .invalid_list_in_mergespec import InvalidListInMergespec, InvalidListInMergespecDict
from .invalid_list_in_parameter import InvalidListInParameter, InvalidListInParameterDict
from .invalid_template400 import InvalidTemplate400, InvalidTemplate400Dict
from .job_pending import JobPending, JobPendingDict
from .job_running import JobRunning, JobRunningDict
from .join_strategy_dto import JoinStrategyDto, JoinStrategyDtoDict
from .join_strategy_dto_data_query_request_dto import (
    JoinStrategyDtoDataQueryRequestDto,
    JoinStrategyDtoDataQueryRequestDtoDict,
)
from .mapping_data import MappingData, MappingDataDict
from .mapping_model import MappingModel, MappingModelDict
from .missing_column import MissingColumn, MissingColumnDict
from .msgresult import Msgresult, MsgresultDict
from .new_custom_field import NewCustomField, NewCustomFieldDict
from .new_standard_field import NewStandardField, NewStandardFieldDict
from .pagination_dto import PaginationDto, PaginationDtoDict
from .pagination_dto_data_query_request_dto import (
    PaginationDtoDataQueryRequestDto,
    PaginationDtoDataQueryRequestDtoDict,
)
from .relationship_definition_dto import RelationshipDefinitionDto, RelationshipDefinitionDtoDict
from .result import Result, ResultDict
from .result_act_on_api1_logo_api import ResultActOnApi1LogoApi, ResultActOnApi1LogoApiDict
from .sort_field_dto import SortFieldDto, SortFieldDtoDict
from .source import Source, SourceDict
from .source_new_custom_field import SourceNewCustomField, SourceNewCustomFieldDict
from .source_ucl_v2_segment_response import SourceUclV2SegmentResponse, SourceUclV2SegmentResponseDict
from .successful_response import SuccessfulResponse, SuccessfulResponseDict
from .suppressed400 import Suppressed400, Suppressed400Dict
from .token_grant_type_password_response import TokenGrantTypePasswordResponse, TokenGrantTypePasswordResponseDict
from .ucl_v2_contact_by_fields_request import UclV2ContactByFieldsRequest, UclV2ContactByFieldsRequestDict
from .ucl_v2_contact_email_request import UclV2ContactEmailRequest, UclV2ContactEmailRequestDict
from .ucl_v2_contact_emails_request import UclV2ContactEmailsRequest, UclV2ContactEmailsRequestDict
from .ucl_v2_contact_external_id_external_id_request import (
    UclV2ContactExternalIdExternalIdRequest,
    UclV2ContactExternalIdExternalIdRequestDict,
)
from .ucl_v2_contact_id_request import UclV2ContactIdRequest, UclV2ContactIdRequestDict
from .ucl_v2_contact_ids_request import UclV2ContactIdsRequest, UclV2ContactIdsRequestDict
from .ucl_v2_contact_request import UclV2ContactRequest, UclV2ContactRequestDict
from .ucl_v2_import_contacts400_error import UclV2ImportContacts400Error, UclV2ImportContacts400ErrorDict
from .ucl_v2_import_contacts400_error_import_contacts import (
    UclV2ImportContacts400ErrorImportContacts,
    UclV2ImportContacts400ErrorImportContactsDict,
)
from .ucl_v2_import_contacts_request import UclV2ImportContactsRequest, UclV2ImportContactsRequestDict
from .ucl_v2_import_contacts_response import UclV2ImportContactsResponse, UclV2ImportContactsResponseDict
from .ucl_v2_import_definition_request import UclV2ImportDefinitionRequest, UclV2ImportDefinitionRequestDict
from .ucl_v2_import_definition_request_update_an_import_definition import (
    UclV2ImportDefinitionRequestUpdateAnImportDefinition,
    UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict,
)
from .ucl_v2_import_definition_response import UclV2ImportDefinitionResponse, UclV2ImportDefinitionResponseDict
from .ucl_v2_import_status_response import UclV2ImportStatusResponse, UclV2ImportStatusResponseDict
from .ucl_v2_schema_field_request import UclV2SchemaFieldRequest, UclV2SchemaFieldRequestDict
from .ucl_v2_schema_field_request_update_fielddefinition import (
    UclV2SchemaFieldRequestUpdateFielddefinition,
    UclV2SchemaFieldRequestUpdateFielddefinitionDict,
)
from .ucl_v2_segment_contacts_request import UclV2SegmentContactsRequest, UclV2SegmentContactsRequestDict
from .ucl_v2_segment_contacts_request_remove_contacts_from_direct_select_segment import (
    UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment,
    UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict,
)
from .ucl_v2_segment_external_id_contacts_request import (
    UclV2SegmentExternalIdContactsRequest,
    UclV2SegmentExternalIdContactsRequestDict,
)
from .ucl_v2_segment_request import UclV2SegmentRequest, UclV2SegmentRequestDict
from .ucl_v2_segment_request_update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated import (
    UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated,
    UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict,
)
from .ucl_v2_segment_response import UclV2SegmentResponse, UclV2SegmentResponseDict
from .ucl_v2_ucl_v2_import_contacts_response import (
    UclV2UclV2ImportContactsResponse,
    UclV2UclV2ImportContactsResponseDict,
)
from .unions import (
    Api1ListResponseUpdateOrMergeAListOneOf,
    Api1ListResponseUpdateOrMergeAListOneOfDict,
    Api1ListStatusResponse,
    Api1ListStatusResponseDict,
    EteV1EmailResponseEteRequest,
    EteV1EmailResponseEteRequestDict,
    UclV2SchemaFieldResponse,
    UclV2SchemaFieldResponseDict,
)
from .update_dataset_request_dto import UpdateDatasetRequestDto, UpdateDatasetRequestDtoDict
from .validation_request_dto import ValidationRequestDto, ValidationRequestDtoDict

__all__ = [
    "enums",
    "unions",
    "Api1CustomeventsRequest",
    "Api1CustomeventsRequestDict",
    "Api1FooterRequest",
    "Api1FooterRequestAddANewFooter",
    "Api1FooterRequestAddANewFooterDict",
    "Api1FooterRequestDict",
    "Api1FormReport400Error",
    "Api1FormReport400ErrorDict",
    "Api1FormReport400ErrorGetFormReport",
    "Api1FormReport400ErrorGetFormReportDict",
    "Api1FormReportResponse",
    "Api1FormReportResponseDict",
    "Api1FormResponse",
    "Api1FormResponseDict",
    "Api1HeaderRequest",
    "Api1HeaderRequestAddAHeader",
    "Api1HeaderRequestAddAHeaderDict",
    "Api1HeaderRequestDict",
    "Api1Image400Error",
    "Api1Image400ErrorAddAnImage",
    "Api1Image400ErrorAddAnImageDict",
    "Api1Image400ErrorDict",
    "Api1Image404Error",
    "Api1Image404ErrorDeleteAnImage",
    "Api1Image404ErrorDeleteAnImageDict",
    "Api1Image404ErrorDict",
    "Api1ImageRequest",
    "Api1ImageRequestDict",
    "Api1ImageRequestUpdateAnImage",
    "Api1ImageRequestUpdateAnImageDict",
    "Api1ImageResponse",
    "Api1ImageResponseDeleteAnImage",
    "Api1ImageResponseDeleteAnImageDict",
    "Api1ImageResponseDict",
    "Api1ImageResponseGetAnImage",
    "Api1ImageResponseGetAnImageDict",
    "Api1ListOptinRequest",
    "Api1ListOptinRequestDict",
    "Api1ListOptoutRequest",
    "Api1ListOptoutRequestDict",
    "Api1ListRecord400Error",
    "Api1ListRecord400ErrorDict",
    "Api1ListRecord400ErrorModel",
    "Api1ListRecord400ErrorModelDict",
    "Api1ListRecordResponse",
    "Api1ListRecordResponseAddAContact",
    "Api1ListRecordResponseAddAContactDict",
    "Api1ListRecordResponseDeleteRecordsFromAList",
    "Api1ListRecordResponseDeleteRecordsFromAListDict",
    "Api1ListRecordResponseDeleteRecordsFromAListWithFailedListAsFailedListList",
    "Api1ListRecordResponseDeleteRecordsFromAListWithFailedListAsFailedListListDict",
    "Api1ListRecordResponseDict",
    "Api1ListRequest",
    "Api1ListRequestDict",
    "Api1ListRequestUpdateOrMergeAList",
    "Api1ListRequestUpdateOrMergeAListDict",
    "Api1ListResponse",
    "Api1ListResponseDict",
    "Api1ListResponseUpdateOrMergeAList",
    "Api1ListResponseUpdateOrMergeAListDict",
    "Api1ListResponseUpdateOrMergeAListOneOf",
    "Api1ListResponseUpdateOrMergeAListOneOfDict",
    "Api1ListStatus400Error",
    "Api1ListStatus400ErrorDict",
    "Api1ListStatus400ErrorGetListUploadStatus",
    "Api1ListStatus400ErrorGetListUploadStatusDict",
    "Api1ListStatusResponse",
    "Api1ListStatusResponseDict",
    "Api1Logo400Error",
    "Api1Logo400ErrorDict",
    "Api1Logo400ErrorModel",
    "Api1Logo400ErrorModelDict",
    "Api1Logo404Error",
    "Api1Logo404ErrorDict",
    "Api1Logo404ErrorModel",
    "Api1Logo404ErrorModelDict",
    "Api1Logo422Error",
    "Api1Logo422ErrorAddALogo",
    "Api1Logo422ErrorAddALogoDict",
    "Api1Logo422ErrorDict",
    "Api1LogoRequest",
    "Api1LogoRequestDict",
    "Api1LogoRequestUpdateALogo",
    "Api1LogoRequestUpdateALogoDict",
    "Api1LogoResponse",
    "Api1LogoResponseDeleteALogo",
    "Api1LogoResponseDeleteALogoDict",
    "Api1LogoResponseDict",
    "Api1LogoResponseGetALogo",
    "Api1LogoResponseGetALogoDict",
    "Api1LogoResponseWithStatus",
    "Api1LogoResponseWithStatusDict",
    "Api1Media400Error",
    "Api1Media400ErrorDict",
    "Api1Media400ErrorUpdateMediaFile",
    "Api1Media400ErrorUpdateMediaFileDict",
    "Api1Media403Error",
    "Api1Media403ErrorAddAMediaFile",
    "Api1Media403ErrorAddAMediaFileDict",
    "Api1Media403ErrorDict",
    "Api1Media404Error",
    "Api1Media404ErrorDeleteAMediaObject",
    "Api1Media404ErrorDeleteAMediaObjectDict",
    "Api1Media404ErrorDict",
    "Api1MediaReport400Error",
    "Api1MediaReport400ErrorDict",
    "Api1MediaReport400ErrorGetMediaReport",
    "Api1MediaReport400ErrorGetMediaReportDict",
    "Api1MediaReportResponse",
    "Api1MediaReportResponseDict",
    "Api1MediaReportTimeline400Error",
    "Api1MediaReportTimeline400ErrorDict",
    "Api1MediaReportTimeline400ErrorGetAMediaTimelineReport",
    "Api1MediaReportTimeline400ErrorGetAMediaTimelineReportDict",
    "Api1MediaReportTimelineResponse",
    "Api1MediaReportTimelineResponseDict",
    "Api1MediaReportViews400Error",
    "Api1MediaReportViews400ErrorDict",
    "Api1MediaReportViews400ErrorGetAMediaViewReport",
    "Api1MediaReportViews400ErrorGetAMediaViewReportDict",
    "Api1MediaReportViewsResponse",
    "Api1MediaReportViewsResponseDict",
    "Api1MediaRequest",
    "Api1MediaRequestAddAMediaFile",
    "Api1MediaRequestAddAMediaFileDict",
    "Api1MediaRequestDict",
    "Api1MediaResponse",
    "Api1MediaResponseDeleteAMediaObject",
    "Api1MediaResponseDeleteAMediaObjectDict",
    "Api1MediaResponseDict",
    "Api1MediaResponseGetMediaFile",
    "Api1MediaResponseGetMediaFileDict",
    "Api1MediaResponseWithStatus",
    "Api1MediaResponseWithStatusDict",
    "Api1Medialink400Error",
    "Api1Medialink400ErrorAddAMediaLink",
    "Api1Medialink400ErrorAddAMediaLinkDict",
    "Api1Medialink400ErrorDict",
    "Api1MedialinkRequest",
    "Api1MedialinkRequestDict",
    "Api1MessageReport400Error",
    "Api1MessageReport400ErrorDict",
    "Api1MessageReport400ErrorModel",
    "Api1MessageReport400ErrorModelDict",
    "Api1MessageReport404Error",
    "Api1MessageReport404ErrorDict",
    "Api1MessageReport404ErrorGetMessageReportDrilldown",
    "Api1MessageReport404ErrorGetMessageReportDrilldownDict",
    "Api1MessageReportResponse",
    "Api1MessageReportResponseDict",
    "Api1MessageReportResponseGetMessageReportDrilldown",
    "Api1MessageReportResponseGetMessageReportDrilldownDict",
    "Api1MessageRequest",
    "Api1MessageRequestDict",
    "Api1MessageRequestUpdateTemplateOrDraftMessage",
    "Api1MessageRequestUpdateTemplateOrDraftMessageDict",
    "Api1MessageResponse",
    "Api1MessageResponseDict",
    "Api1MessageSendRequest",
    "Api1MessageSendRequestDict",
    "Api1MessageSendRequestResendAMessage",
    "Api1MessageSendRequestResendAMessageDict",
    "Api1PageReport400Error",
    "Api1PageReport400ErrorDict",
    "Api1PageReport400ErrorGetLandingPageReport",
    "Api1PageReport400ErrorGetLandingPageReportDict",
    "Api1PageReportResponse",
    "Api1PageReportResponseDict",
    "Api1PageResponse",
    "Api1PageResponseDict",
    "Api1SubscriptionOptoutRequest",
    "Api1SubscriptionOptoutRequestDict",
    "Api1SubscriptionSetcategoriesRequest",
    "Api1SubscriptionSetcategoriesRequestDict",
    "Api1UserResponse",
    "Api1UserResponseDict",
    "Condition",
    "ConditionDict",
    "CreateDatasetRequestDto",
    "CreateDatasetRequestDtoDict",
    "CreateSchemaRequestDto",
    "CreateSchemaRequestDtoDict",
    "Data",
    "DataDict",
    "DataQueryRequestDto",
    "DataQueryRequestDtoDict",
    "DataUclV2ImportDefinitionResponse",
    "DataUclV2ImportDefinitionResponseDict",
    "DeleteRecordsRequestDto",
    "DeleteRecordsRequestDtoDict",
    "Details",
    "DetailsDict",
    "Entry",
    "EntryActOnApi1ImageApi",
    "EntryActOnApi1ImageApiDict",
    "EntryActOnApi1MediaApi",
    "EntryActOnApi1MediaApiDict",
    "EntryActOnApi1PageApi",
    "EntryActOnApi1PageApiDict",
    "EntryDict",
    "EteV1Email500Error",
    "EteV1Email500ErrorDict",
    "EteV1Email500ErrorEteRequest",
    "EteV1Email500ErrorEteRequestDict",
    "EteV1EmailResponse",
    "EteV1EmailResponseDict",
    "EteV1EmailResponseEteRequest",
    "EteV1EmailResponseEteRequestDict",
    "Expression",
    "ExpressionDict",
    "FailedList",
    "FailedListDict",
    "FieldDefinitionDto",
    "FieldDefinitionDtoDict",
    "Filter",
    "FilterDict",
    "HttpErrorResponse",
    "HttpErrorResponseDict",
    "HttpErrorResponseError",
    "HttpErrorResponseErrorDict",
    "IncomingTraffic",
    "IncomingTrafficDict",
    "InputFileMissing",
    "InputFileMissingDict",
    "InvalidListInMergespec",
    "InvalidListInMergespecDict",
    "InvalidListInParameter",
    "InvalidListInParameterDict",
    "InvalidTemplate400",
    "InvalidTemplate400Dict",
    "JobPending",
    "JobPendingDict",
    "JobRunning",
    "JobRunningDict",
    "JoinStrategyDto",
    "JoinStrategyDtoDataQueryRequestDto",
    "JoinStrategyDtoDataQueryRequestDtoDict",
    "JoinStrategyDtoDict",
    "MappingData",
    "MappingDataDict",
    "MappingModel",
    "MappingModelDict",
    "MissingColumn",
    "MissingColumnDict",
    "Msgresult",
    "MsgresultDict",
    "NewCustomField",
    "NewCustomFieldDict",
    "NewStandardField",
    "NewStandardFieldDict",
    "PaginationDto",
    "PaginationDtoDataQueryRequestDto",
    "PaginationDtoDataQueryRequestDtoDict",
    "PaginationDtoDict",
    "RelationshipDefinitionDto",
    "RelationshipDefinitionDtoDict",
    "Result",
    "ResultActOnApi1LogoApi",
    "ResultActOnApi1LogoApiDict",
    "ResultDict",
    "SortFieldDto",
    "SortFieldDtoDict",
    "Source",
    "SourceDict",
    "SourceNewCustomField",
    "SourceNewCustomFieldDict",
    "SourceUclV2SegmentResponse",
    "SourceUclV2SegmentResponseDict",
    "SuccessfulResponse",
    "SuccessfulResponseDict",
    "Suppressed400",
    "Suppressed400Dict",
    "TokenGrantTypePasswordResponse",
    "TokenGrantTypePasswordResponseDict",
    "UclV2ContactByFieldsRequest",
    "UclV2ContactByFieldsRequestDict",
    "UclV2ContactEmailRequest",
    "UclV2ContactEmailRequestDict",
    "UclV2ContactEmailsRequest",
    "UclV2ContactEmailsRequestDict",
    "UclV2ContactExternalIdExternalIdRequest",
    "UclV2ContactExternalIdExternalIdRequestDict",
    "UclV2ContactIdRequest",
    "UclV2ContactIdRequestDict",
    "UclV2ContactIdsRequest",
    "UclV2ContactIdsRequestDict",
    "UclV2ContactRequest",
    "UclV2ContactRequestDict",
    "UclV2ImportContacts400Error",
    "UclV2ImportContacts400ErrorDict",
    "UclV2ImportContacts400ErrorImportContacts",
    "UclV2ImportContacts400ErrorImportContactsDict",
    "UclV2ImportContactsRequest",
    "UclV2ImportContactsRequestDict",
    "UclV2ImportContactsResponse",
    "UclV2ImportContactsResponseDict",
    "UclV2ImportDefinitionRequest",
    "UclV2ImportDefinitionRequestDict",
    "UclV2ImportDefinitionRequestUpdateAnImportDefinition",
    "UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict",
    "UclV2ImportDefinitionResponse",
    "UclV2ImportDefinitionResponseDict",
    "UclV2ImportStatusResponse",
    "UclV2ImportStatusResponseDict",
    "UclV2SchemaFieldRequest",
    "UclV2SchemaFieldRequestDict",
    "UclV2SchemaFieldRequestUpdateFielddefinition",
    "UclV2SchemaFieldRequestUpdateFielddefinitionDict",
    "UclV2SchemaFieldResponse",
    "UclV2SchemaFieldResponseDict",
    "UclV2SegmentContactsRequest",
    "UclV2SegmentContactsRequestDict",
    "UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment",
    "UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict",
    "UclV2SegmentExternalIdContactsRequest",
    "UclV2SegmentExternalIdContactsRequestDict",
    "UclV2SegmentRequest",
    "UclV2SegmentRequestDict",
    "UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated",
    "UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict",
    "UclV2SegmentResponse",
    "UclV2SegmentResponseDict",
    "UclV2UclV2ImportContactsResponse",
    "UclV2UclV2ImportContactsResponseDict",
    "UpdateDatasetRequestDto",
    "UpdateDatasetRequestDtoDict",
    "ValidationRequestDto",
    "ValidationRequestDtoDict",
]
