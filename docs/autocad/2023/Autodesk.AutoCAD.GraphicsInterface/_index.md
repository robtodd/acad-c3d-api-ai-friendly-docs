### Description

This is namespace Autodesk.AutoCAD.GraphicsInterface.

### Dynamic-Link Library (DLL)

AcDbMgd.dll

### Classes

| Class | Description |
| --- | --- |
| [ClipBoundary](ClipBoundary.md) | This .NET class wraps the `AcGiClipBoundary` ObjectARX struct.`ClipBoundary` is used to pass a clip boundary specification from a drawable... [more](ClipBoundary.md) |
| [CommonDraw](CommonDraw.md) | This .NET class wraps the `AcGiCommonDraw` ObjectARX class.`CommonDraw` abstracts out the commonality between `ViewportDraw` and `WorldDraw`. This allows... [more](CommonDraw.md) |
| [Context](Context.md) | This .NET class wraps the `AcGiContext` ObjectARX class.The context can be thought of as the root object of the... [more](Context.md) |
| [ContextualColors](ContextualColors.md) | This .NET class wraps the `AcGiContextualColors` ObjectARX class.This class returns color information for objects that can have different colors... [more](ContextualColors.md) |
| [DistantLightTraits](DistantLightTraits.md) | This .NET class wraps the `AcGiDistantLightTraits` ObjectARX class.`DistantLightTraits` represents a distant light source, whose light is emitted in parallel... [more](DistantLightTraits.md) |
| [Drawable](Drawable.md) | This .NET class wraps the `AcGiDrawable` ObjectARX class.All graphical objects, both transient and persistent, will implement a drawable interface.... [more](Drawable.md) |
| [DrawableOverrule](DrawableOverrule.md) | This .NET class wraps the ObjectARX class [AcGiDrawableOverrule](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiDrawableOverrule). |
| [DrawableTraits](DrawableTraits.md) | This .NET class wraps the `AcGiDrawableTraits` ObjectARX class.This class allows a drawable to express its graphical traits to the... [more](DrawableTraits.md) |
| [EdgeData](EdgeData.md) | This .NET class wraps the `AcGiEdgeData` ObjectARX class.`EdgeData` is a container for the optional data that can be specified... [more](EdgeData.md) |
| [FaceData](FaceData.md) | This .NET class wraps the `AcGiFaceData` ObjectARX class.This class is a container for the optional data that can be... [more](FaceData.md) |
| [Fill](Fill.md) | This is class Autodesk.AutoCAD.GraphicsInterface.Fill. |
| [GdiDrawObject](GdiDrawObject.md) | This .Net class wraps the ObjectARX class [AcGiGdiDrawObject](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiGdiDrawObject).Implement this interface so that a GDI owner object can use the... [more](GdiDrawObject.md) |
| [GenericTexture](GenericTexture.md) | This .NET class wraps the `AcGiGenericTexture` ObjectARX class.`GenericTexture` consists of a generic collection of parameters that represents a procedural... [more](GenericTexture.md) |
| [Geometry](Geometry.md) | This .NET class wraps the `AcGiGeometry` ObjectARX class.`Geometry` abstracts out the commonality between `ViewportGeometry` and `WorldGeometry`. To maintain... [more](Geometry.md) |
| [Glyph](Glyph.md) | This .NET class wraps the `AcGiGlyph` ObjectARX class.`Glyph` is used to provide the graphics primitives for drawing a glyph... [more](Glyph.md) |
| [GradientBackgroundTraits](GradientBackgroundTraits.md) | This .NET class wraps the `AcGiGradientBackgroundTraits` ObjectARX class.`GradientBackgroundTraits` represents a gradient background to the underlying display system. An instance... [more](GradientBackgroundTraits.md) |
| [GradientFill](GradientFill.md) | This is class Autodesk.AutoCAD.GraphicsInterface.GradientFill. |
| [GroundPlaneBackgroundTraits](GroundPlaneBackgroundTraits.md) | This .NET class wraps the `AcGiGroundPlaneBackgroundTraits` ObjectARX class. It represents a ground plane background to the underlying display system. |
| [HatchPattern](HatchPattern.md) | This is class Autodesk.AutoCAD.GraphicsInterface.HatchPattern. |
| [HatchPatternDefinition](HatchPatternDefinition.md) | This is class Autodesk.AutoCAD.GraphicsInterface.HatchPatternDefinition. |
| [IBLBackgroundTraits](IBLBackgroundTraits.md) | This class enables IBL background definitions to be elaborated to AcGi implementations. |
| [ImageBackgroundTraits](ImageBackgroundTraits.md) | This .NET class wraps the `AcGiImageBackgroundTraits` ObjectARX class.It represents an image background to the underlying display system. An instance... [more](ImageBackgroundTraits.md) |
| [ImageBGRA32](ImageBGRA32.md) | This .NET class wraps the `AcGiImageBGRA32` ObjectARX class.Image class for storing the color with a red, green, and blue... [more](ImageBGRA32.md) |
| [ImageFileTexture](ImageFileTexture.md) | This .NET class wraps the `AcGiImageFileTexture` ObjectARX class. It represents a file based image texture. |
| [ImageTexture](ImageTexture.md) | This .NET class wraps the `AcGiImageTexture` ObjectARX class. It's an abstract class representing an image based texture. |
| [LightAttenuation](LightAttenuation.md) | This .NET class wraps the `AcGiLightAttenuation` ObjectARX class. This is a container class for light attenuation properties. |
| [LightTraits](LightTraits.md) | This .NET class wraps the `AcGiLightTraits` ObjectARX class.Parent class for interfaces passed to `Light` objects in the implementation of... [more](LightTraits.md) |
| [Mapper](Mapper.md) | This .NET class wraps the `AcGiMapper` ObjectARX class. The `Mapper` class defines mappers. Mappers determine how an `MaterialMap` is positioned,... [more](Mapper.md) |
| [MarbleTexture](MarbleTexture.md) | This .NET class wraps the `AcGiMarbleTexture` ObjectARX class. It represents a "marble" procedural texture. |
| [MaterialColor](MaterialColor.md) | This .NET class wraps the `AcGiMaterialColor` ObjectARX class. It defines material component colors by color method and color value. |
| [MaterialMap](MaterialMap.md) | This .NET class wraps the `AcGiMaterialMap` ObjectARX class. It defines material component maps. Maps are described by dimension, source, format,... [more](MaterialMap.md) |
| [MaterialTexture](MaterialTexture.md) | This .NET class wraps the `AcGiMaterialTexture` ObjectARX class. This the abstract Base class for all material textures. |
| [MaterialTraits](MaterialTraits.md) | This .NET class wraps the `AcGiMaterialTraits` ObjectARX class. This class allows material definitions to be expanded to implementations. |
| [NonEntityTraits](NonEntityTraits.md) | This .NET class wraps the `AcGiNonEntityTraits` ObjectARX class. The `NonEntityTraits` class implements empty `DrawableTraits` and `AcGiSubEntityTraits` interfaces to allow non-entity... [more](NonEntityTraits.md) |
| [PhotographicExposureParameters](PhotographicExposureParameters.md) | Container class for all photographic exposure parameters. |
| [PointLightTraits](PointLightTraits.md) | This .NET class wraps the `AcGiPointLightTraits` ObjectARX class. This class represents a point light source, whose light is emitted in... [more](PointLightTraits.md) |
| [Polyline](Polyline.md) | This .NET class wraps the ObjectARX [AcGiPolyline Class](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiPolyline). |
| [PolylineCollection](PolylineCollection.md) | This .NET class wraps the ObjectARX [AcGiPolyline Class](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiPolyline). |
| [ProceduralTexture](ProceduralTexture.md) | This .NET class wraps the `AcGiProceduralTexture` ObjectARX class. It serves as the base for various procedural material textures. |
| [RapidRTRenderSettingsTraits](RapidRTRenderSettingsTraits.md) | Abstract interface class that controls all the rendering settings. |
| [RenderEnvironmentTraits](RenderEnvironmentTraits.md) | This .NET class wraps the `AcGiRenderEnvironmentTraits` ObjectARX class. It represents render environment (fog and environment map) to the underlying display... [more](RenderEnvironmentTraits.md) |
| [RenderSettingsTraits](RenderSettingsTraits.md) | This .NET class wraps the `AcGiRenderSettingsTraits` ObjectARX class. It represents render settings to the underlying display system. |
| [ShadowParameters](ShadowParameters.md) | This .NET class wraps the `AcGiShadowParameters` ObjectARX class. This is a container class for all shadow related light properties. |
| [SkyBackgroundTraits](SkyBackgroundTraits.md) | This .NET class wraps the `AcGiSkyBackgroundTraits` ObjectARX class. This class enables sky background definitions to be elaborated to graphics interface... [more](SkyBackgroundTraits.md) |
| [SkyParameters](SkyParameters.md) | This .NET class wraps the `AcGiSkyParameters` ObjectARX class. This is a container class for all sky-related sun properties. |
| [SolidBackgroundTraits](SolidBackgroundTraits.md) | This .NET class wraps the `AcGiSolidBackgroundTraits` ObjectARX class. Represents a solid background to the underlying display system. An instance of... [more](SolidBackgroundTraits.md) |
| [SpotLightTraits](SpotLightTraits.md) | This .NET class wraps the `AcGiSpotLightTraits` ObjectARX class. This class represents a spotlight source. Spotlights emit lights in a specific... [more](SpotLightTraits.md) |
| [StandardLightTraits](StandardLightTraits.md) | This .NET class wraps the `AcGiStandardLightTraits` ObjectARX class.This intermediate class represents a standard, or non-photometric light. It defines properties... [more](StandardLightTraits.md) |
| [SubEntityTraits](SubEntityTraits.md) | This .NET class wraps the `AcGiSubEntityTraits` ObjectARX class.This class is used to control the current values of the color,... [more](SubEntityTraits.md) |
| [TextStyle](TextStyle.md) | This .NET class wraps the `AcGiTextStyle` ObjectARX class. This class is used to set the display attributes of text. It... [more](TextStyle.md) |
| [ToneOperatorParameters](ToneOperatorParameters.md) | This .NET class wraps the `AcGiToneOperatorParameters` ObjectARX class. `ToneOperatorParameters` is a container class for all tone operator parameters. |
| [TransientManager](TransientManager.md) | This .NET class wraps the `AcGiTransientManager` ObjectARX class.Abstract base of transient manager. Developers can manage transients through this interface,... [more](TransientManager.md) |
| [VertexData](VertexData.md) | This .NET class wraps the `AcGiVertexData` ObjectARX class. This class is a container for the optional data that can be... [more](VertexData.md) |
| [Viewport](Viewport.md) | This .NET class wraps the `AcGiViewport` ObjectARX class.This class is used to pass back information to the user about... [more](Viewport.md) |
| [ViewportDraw](ViewportDraw.md) | This .NET class wraps the `AcGiViewportDraw` ObjectARX class.The `ViewportDraw` class is a container class that provides the ability to... [more](ViewportDraw.md) |
| [ViewportGeometry](ViewportGeometry.md) | This .NET class wraps the `AcGiViewportGeometry` ObjectARX class.This class is responsible for inserting geometry into the graphics cache for... [more](ViewportGeometry.md) |
| [ViewportTraits](ViewportTraits.md) | This .NET class wraps the `AcGiViewportTraits` ObjectARX class.Viewports, on both Model and Layout tabs, now receive a call to... [more](ViewportTraits.md) |
| [VisualStyle](VisualStyle.md) | This .NET class wraps the `AcGiVisualStyle` ObjectARX class. This class defines a Visual Style - a collection of visual properties... [more](VisualStyle.md) |
| [VisualStyleTraits](VisualStyleTraits.md) | This .NET class wraps the `AcGiVisualStyleTraits` ObjectARX class. This class defines the visual style traits. Derived from `DrawableTraits`, this... [more](VisualStyleTraits.md) |
| [WebLightTraits](WebLightTraits.md) | This .NET class wraps the `AcGiWebLightTraits` ObjectARX class. This class is an extended point light interface allowing for photometric web... [more](WebLightTraits.md) |
| [WoodTexture](WoodTexture.md) | This .NET class wraps the `AcGiWoodTexture` ObjectARX class. It's an `ProceduralTexture` derived class representing a "wood" procedural texture. |
| [WorldGeometry](WorldGeometry.md) | This .NET class wraps the `AcGiWorldGeometry` ObjectARX class.This class is responsible for inserting geometry into the graphics cache for... [more](WorldGeometry.md) |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [ArcType](ArcType.md) | This .NET class wraps the `AcGiArcType` ObjectARX class. `ArcType` is the enumeration of type of arcs. |
| [AttenuationType](AttenuationType.md) | This .NET class wraps the `AttenuationType` ObjectARX class. `AttenuationType` gives the type of attenuation, or decay, for this light. This... [more](AttenuationType.md) |
| [AutoTransform](AutoTransform.md) | This .NET class wraps the `AcGiMapper.AutoTransform` ObjectARX class.This enumeration provides values that describe the automatic transform mode of the... [more](AutoTransform.md) |
| [ChannelFlags](ChannelFlags.md) | This .NET class wraps the `ChannelFlags` ObjectARX class. It's an enumeration of Material Channels in use. |
| [DefaultLightingType](DefaultLightingType.md) | This .NET enum wraps the `AcGiViewportTraits::DefaultLightingType` ObjectARX enum.Enumerates the types of default lights available for viewports and full renders. |
| [DeviationType](DeviationType.md) | This .NET class wraps the `AcGiDeviationType` ObjectARX class. |
| [DrawableAttributes](DrawableAttributes.md) | This .NET class wraps the [AcGiDrawable::SetAttributesFlags](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiDrawable__SetAttributesFlags) ObjectARX enum. |
| [DrawableType](DrawableType.md) | This .NET class wraps the `AcGiDrawable::DrawableType` ObjectARX class. Indicates the type of a drawable object. By default the type on... [more](DrawableType.md) |
| [DrawFlags](DrawFlags.md) | This .NET class wraps the `AcGiSubEntityTraits::DrawFlags` ObjectARX class. This is an enumeration of valid bitmasks for calls to the `setDrawFlags()... more` |
| [ExtendedLightShape](ExtendedLightShape.md) | This .NET class wraps the AcGiShadowParameters2::ExtendedLightShape ObjectARX class.It gives the collection of shape of the extended light source. |
| [ExteriorDaylightMode](ExteriorDaylightMode.md) | This .NET enum wraps the `AcGiToneOperatorParameters::ExteriorDaylightMode` ObjectARX enum.It provides the exterior daylight modes for the tone operator. |
| [FillType](FillType.md) | This .NET enum wraps the `AcGiFillType` ObjectARX enum.Primitives that can be filled are circles, polygons, shells, meshes, text, arc... [more](FillType.md) |
| [FinalGatherMode](FinalGatherMode.md) | This .NET enum wraps the `AcGiMaterialTraits2::FinalGatherMode` ObjectARX enum.Indicates the final gathering. |
| [GlobalIlluminationMode](GlobalIlluminationMode.md) | This .NET enum wraps the `AcGiMaterialTraits2::GlobalIlluminationMode` ObjectARX enum. It indicates the global illumination mode to be set. |
| [GradientType](GradientType.md) | This is record Autodesk.AutoCAD.GraphicsInterface.GradientType. |
| [HighlightStyle](HighlightStyle.md) | This .NET enum is a wrapper for [AcGiHighlightStyle](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiHighlightStyle) |
| [IlluminationModel](IlluminationModel.md) | This .NET class wraps the `IlluminationModel` ObjectARX class. It specifies what illumination model is used in the advanced rendering process... [more](IlluminationModel.md) |
| [ImageOrg](ImageOrg.md) | This .NET enum wraps the `AcGiImageOrg` ObjectARX enum. It gives the pixel organization scheme of the source image file. |
| [ImageSource](ImageSource.md) | This .NET enum wraps the `AcGiViewportGeometry::ImageSource` ObjectARX enum. It defines where images come from. |
| [Linetype](Linetype.md) | This .NET class wraps the AcGiEdgeStyle::Linetype ObjectARX class. It describes an enumeration representing the types of line patterns that can be... [more](Linetype.md) |
| [LuminanceMode](LuminanceMode.md) | This .NET class wraps the `AcGiMaterialTraits2::luminanceMode` ObjectARX class. It obtains the luminance mode of the material. |
| [MapChannel](MapChannel.md) | This .NET class wraps the `AcGiVertexData::MapChannel` ObjectARX class.The material map channel to which the mapping coordinates are to be... [more](MapChannel.md) |
| [MapFilter](MapFilter.md) | Represents the map filter types. |
| [Method](Method.md) | This .NET enum wraps the `AcGiMaterialColor::Method` ObjectARX enum. It provides values that define the color method used by `setMethod()` and... [more](Method.md) |
| [Mode](Mode.md) | This .NET enum wraps the `AcGiMaterialTraits::Mode` ObjectARX enum. It is an enumeration of material modes. |
| [NormalMapMethod](NormalMapMethod.md) | This .NET enum wraps the `AcGiMaterialTraits2::NormalMapMethod` enum.This enum defines the normal maps. |
| [OrientationBehavior](OrientationBehavior.md) | This enum defines the orientation transform behavior of transient graphics. |
| [OrientationType](OrientationType.md) | This .NET enum wraps the `AcGiOrientationType` ObjectARX enum. It gives the current orientation type for vertices. The orientation type indicates... [more](OrientationType.md) |
| [PositionBehavior](PositionBehavior.md) | This enum defines the position transform behavior of transient graphics. |
| [ProceduralTextureType](ProceduralTextureType.md) | This .NET enum wraps the `AcGiProceduralTexture::Type` ObjectARX enum.Enumerates the different procedural textures. |
| [Projection](Projection.md) | This .NET enum wraps the `AcGiMapper::Projection` ObjectARX enum.This enumeration provides values that describe the mapping projection of the mapper. |
| [RapidRTFilterType](RapidRTFilterType.md) | Filter Type.The enumeration to specify the filter types. |
| [RapidRTLightingMode](RapidRTLightingMode.md) | Lighting Mode.The enumeration to specify the light mode. |
| [RapidRTQuitCondition](RapidRTQuitCondition.md) | The enumeration to specify the quit condition. One is by render time, the other by render level. |
| [RegenType](RegenType.md) | This .NET enum wraps the `AcGiRegenType` ObjectARX enum. It describes the types of elaboration that can occur on regeneration. |
| [ScaleBehavior](ScaleBehavior.md) | This enum defines the scale transform behavior of transient graphics. |
| [SelectionFlags](SelectionFlags.md) | This .NET enum is a wrapper for AcGiSubEntityTraits::SelectionFlags. |
| [ShadowFlags](ShadowFlags.md) | This .NET class wraps the `ShadowFlags` ObjectARX class. This is an enumeration of valid bitmasks for the current shadow display... [more](ShadowFlags.md) |
| [ShadowType](ShadowType.md) | This .NET enum wraps the `AcGiShadowParameters::ShadowType` ObjectARX enum. It gives the method used to calculate shadows. |
| [Source](Source.md) | This .NET class wraps the `AcGiMaterialMap::Source` ObjectARX class. This enumeration provides values that describe the source of an `MaterialMap` object's... [more](Source.md) |
| [Tiling](Tiling.md) | This .NET enum wraps the `AcGiMapper::Tiling` ObjectARX enum. This enumeration provides values that describe the tiling method of the mapper.... [more](Tiling.md) |
| [TransientDrawingMode](TransientDrawingMode.md) | This .NET enum wraps the `AcGiTransientDrawingMode` ObjectARX enum.This enum defines the drawing mode of transient. Under a 2d graphics... [more](TransientDrawingMode.md) |
| [TransparencyMode](TransparencyMode.md) | This enum defines the transparency mode to display the image with. |
| [VariantType](VariantType.md) | This .NET class wraps the `AcGiVariant::VariantType` ObjectARX class. It describes the current type assigned to the `Variant` class. |
| [VisualStyleOperation](VisualStyleOperation.md) | This .NET enum wraps the ObjectARX enum [AcGiVisualStyleOperations::Operation](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleOperations__Operation). |
| [VisualStyleProperty](VisualStyleProperty.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::Property](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__Property).It describes the properties that can be set/get on a visual style.... [more](VisualStyleProperty.md) |
| [VisualStyleType](VisualStyleType.md) | This .NET class wraps the `AcGiVisualStyle::Type` ObjectARX class.Describes the type of Visual Style that is in effect. |
| [VSDisplayShadowType](VSDisplayShadowType.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties.DisplayShadowType](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__DisplayShadowType).It describes the type of shadow to enable. |
| [VSDisplayStyles](VSDisplayStyles.md) | This .NET class wraps the ObjectARX bitfield enum [AcGiVisualStyleProperties::DisplayStyle](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__DisplayStyles).It describes the combination of enabled display settings. |
| [VSEdgeJitterAmount](VSEdgeJitterAmount.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::EdgeJitterAmount](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeJitterAmount).It describes the amount of jitter effect to apply to edges. |
| [VSEdgeLinePattern](VSEdgeLinePattern.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::EdgeLinePattern](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeLinePattern).It describes the raster-based line patterns to apply to edges. |
| [VSEdgeModel](VSEdgeModel.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::EdgeModel](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeModel).It describes the model to use as a source of edges. |
| [VSEdgeModifiers](VSEdgeModifiers.md) | This .NET class wraps the ObjectARX bitfield enum [AcGiVisualStyleProperties::EdgeModifier](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeModifiers).It describes the combination of modifiers to apply to displayed... [more](VSEdgeModifiers.md) |
| [VSEdgeStyles](VSEdgeStyles.md) | This .NET class wraps the ObjectARX bitfield enum [AcGiVisualStyleProperties::EdgeStyle](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__EdgeStyles).It describes the combination of edge styles to display. |
| [VSFaceColorMode](VSFaceColorMode.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::FaceColorMode](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__FaceColorMode).It describes modifications that affect the color of a face before any... [more](VSFaceColorMode.md) |
| [VSFaceLightingModel](VSFaceLightingModel.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::FaceLightingModel](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__FaceLightingModel).It describes the lighting model to apply to the faces of drawables.... [more](VSFaceLightingModel.md) |
| [VSFaceLightingQuality](VSFaceLightingQuality.md) | This .NET class wraps the ObjectARX enum [AcGiVisualStyleProperties::FaceLightingQuality](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__FaceLightingQuality).It describes the calculation method used for application of lighting effects to... [more](VSFaceLightingQuality.md) |
| [VSFaceModifiers](VSFaceModifiers.md) | This .NET class wraps the ObjectARX bitfield enum [AcGiVisualStyleProperties::FaceModifier](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcGiVisualStyleProperties__FaceModifiers).It describes modifications to faces made before any lighting and... [more](VSFaceModifiers.md) |
| [WebFileType](WebFileType.md) | This .NET class wraps the `AcGiWebLightTraits::WebFileType` ObjectARX class.Types of web files. |
| [WebSymmetry](WebSymmetry.md) | This .NET class wraps the `AcGiWebLightTraits::WebSymmetry` ObjectARX class.Types of symmetry in the web file. |

### Structures

| Structure | Description |
| --- | --- |
| [ColorRGB](ColorRGB.md) | This .NET class wraps the `AcGiColorRGB` ObjectARX class. It's a `Color` class for storing the color with a red, green,... [more](ColorRGB.md) |
| [ColorRGBA](ColorRGBA.md) | This .NET class wraps the `AcGiColorRGBA` ObjectARX class. It's a `Color` class for storing the color with a red, green,... [more](ColorRGBA.md) |
| [FontDescriptor](FontDescriptor.md) | This .NET class wraps certain elements within the `AcGiTextStyle` ObjectARX class.This class encapsulates properties that describe the following font... [more](FontDescriptor.md) |
| [FrontAndBackClipping](FrontAndBackClipping.md) | This class encapsulates the data returned by the `Viewport.getFrontAndBackClipValues()` ObjectARX function.Fills in the parameters with information about the existence... [more](FrontAndBackClipping.md) |
| [MaterialDiffuseComponent](MaterialDiffuseComponent.md) | This class gives the diffuse component of the material. |
| [MaterialNormalMapComponent](MaterialNormalMapComponent.md) | This class stores to a pointer the material map for the normal map channel of the material, the method used... [more](MaterialNormalMapComponent.md) |
| [MaterialOpacityComponent](MaterialOpacityComponent.md) | This class gives the opacity component of the material. |
| [MaterialRefractionComponent](MaterialRefractionComponent.md) | This class gives the refraction component of the material. |
| [MaterialSpecularComponent](MaterialSpecularComponent.md) | This class gives the specular component of the material. |
| [PixelBGRA32](PixelBGRA32.md) | This .NET struct wraps the `AcGiPixelBGRA32` ObjectARX class.This is a color struct for storing the color with a red,... [more](PixelBGRA32.md) |
